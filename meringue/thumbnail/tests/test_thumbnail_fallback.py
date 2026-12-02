"""
One broken image must not break the whole response: thumbnail fields and shortcuts log any
thumbnail error and return the dummy image.
"""

import logging
from unittest import mock

import pytest

from meringue.thumbnail.drf_fields import MImageField
from meringue.thumbnail.drf_fields import MImageSetField
from meringue.thumbnail.dummy import get_dummy_image_url
from meringue.thumbnail.shortcuts import get_thumbnail
from meringue.thumbnail.tests.test_storage_access import SOURCE_NAME
from meringue.thumbnail.tests.test_storage_access import ClientError
from meringue.thumbnail.tests.test_storage_access import CountingStorage
from meringue.thumbnail.tests.test_storage_access import FakeFieldFile
from meringue.thumbnail.tests.test_storage_access import FakeS3Storage
from meringue.thumbnail.tests.test_storage_access import make_jpeg
from meringue.thumbnail.tests.test_storage_access import source_storage  # noqa: F401
from meringue.thumbnail.tests.test_storage_access import thumbnail_storage  # noqa: F401

IMAGE_FIELD = MImageField(size=(10, 10))
IMAGE_SET_FIELD = MImageSetField(size=(10, 10), dimensions=(1, 2))


def image_set_dummy():
    return [{"url": get_dummy_image_url(IMAGE_SET_FIELD.job_chains[1]), "type": "image/png"}]


def error_records(caplog):
    return [
        r for r in caplog.records if r.name == "meringue.thumbnail" and r.levelno >= logging.ERROR
    ]


@pytest.fixture()
def broken_storage():
    return CountingStorage({SOURCE_NAME: b"definitely not an image"})


@pytest.fixture()
def access_denied_s3_storage():
    storage = FakeS3Storage({SOURCE_NAME: make_jpeg()})
    storage.bucket.Object.side_effect = None
    storage.bucket.Object.return_value.get.side_effect = ClientError("AccessDenied")
    return storage


# BROKEN SOURCE ####################################################################################


def test_image_field_broken_source(broken_storage, thumbnail_storage, caplog):  # noqa: F811
    result = IMAGE_FIELD.to_representation(FakeFieldFile(SOURCE_NAME, broken_storage))

    assert result == get_dummy_image_url()
    [record] = error_records(caplog)
    assert SOURCE_NAME in record.getMessage()
    assert record.exc_info is not None  # traceback is logged
    assert thumbnail_storage.calls["save"] == 0


def test_image_set_field_broken_source(broken_storage, thumbnail_storage, caplog):  # noqa: F811
    result = IMAGE_SET_FIELD.to_representation(FakeFieldFile(SOURCE_NAME, broken_storage))

    assert result == image_set_dummy()
    [record] = error_records(caplog)
    assert SOURCE_NAME in record.getMessage()
    assert record.exc_info is not None


# STORAGE ERRORS ###################################################################################


@pytest.mark.parametrize("field, dummy", [(IMAGE_FIELD, None), (IMAGE_SET_FIELD, "set")])
def test_s3_access_denied_on_read(
    field,
    dummy,
    access_denied_s3_storage,
    thumbnail_storage,  # noqa: F811
    caplog,
):
    result = field.to_representation(FakeFieldFile(SOURCE_NAME, access_denied_s3_storage))

    assert result == (image_set_dummy() if dummy else get_dummy_image_url())
    [record] = error_records(caplog)
    assert record.exc_info[0] is ClientError


@pytest.mark.parametrize("field, dummy", [(IMAGE_FIELD, None), (IMAGE_SET_FIELD, "set")])
def test_error_on_thumbnail_save(
    field,
    dummy,
    source_storage,  # noqa: F811
    thumbnail_storage,  # noqa: F811
    caplog,
):
    with mock.patch.object(thumbnail_storage, "_save", side_effect=ClientError("AccessDenied")):
        result = field.to_representation(FakeFieldFile(SOURCE_NAME, source_storage))

    assert result == (image_set_dummy() if dummy else get_dummy_image_url())
    [record] = error_records(caplog)
    assert record.exc_info is not None


def test_wrong_job_chain(source_storage, thumbnail_storage, caplog):  # noqa: F811
    field = MImageField(job_chain=["no_such_action"])

    assert (
        field.to_representation(FakeFieldFile(SOURCE_NAME, source_storage)) == get_dummy_image_url()
    )
    assert error_records(caplog)[0].exc_info is not None


# MISSING SOURCE ###################################################################################


@pytest.mark.parametrize("field, dummy", [(IMAGE_FIELD, None), (IMAGE_SET_FIELD, "set")])
def test_missing_source_is_logged_without_traceback(
    field,
    dummy,
    thumbnail_storage,  # noqa: F811
    caplog,
):
    result = field.to_representation(FakeFieldFile(SOURCE_NAME, CountingStorage()))

    assert result == (image_set_dummy() if dummy else get_dummy_image_url())
    [record] = error_records(caplog)
    assert record.getMessage() == f"File `{SOURCE_NAME}` not found"
    assert record.exc_info is None


# PARTIAL IMAGE SET ################################################################################


def test_image_set_error_on_second_dimension(
    source_storage,  # noqa: F811
    thumbnail_storage,  # noqa: F811
    caplog,
):
    """1x is made, 2x fails: the whole set is replaced by the dummy, not a half-filled srcset."""

    save = thumbnail_storage._save
    error = ClientError("InternalError")

    def fail_after_1x(name, content):
        if thumbnail_storage.calls["save"] >= 2:  # 1x original and 1x webp are saved
            raise error
        return save(name, content)

    with mock.patch.object(thumbnail_storage, "_save", side_effect=fail_after_1x):
        result = IMAGE_SET_FIELD.to_representation(FakeFieldFile(SOURCE_NAME, source_storage))

    assert result == image_set_dummy()
    assert thumbnail_storage.calls["save"] == 2
    assert len(error_records(caplog)) == 1


# SHORTCUT #########################################################################################


def test_shortcut_broken_source(broken_storage, thumbnail_storage, caplog):  # noqa: F811
    job_chain = ["s:10x10", "resize"]

    result = get_thumbnail(FakeFieldFile(SOURCE_NAME, broken_storage), job_chain)

    assert result == get_dummy_image_url(job_chain)
    [record] = error_records(caplog)
    assert SOURCE_NAME in record.getMessage()
    assert record.exc_info is not None


def test_shortcut_broken_local_file(tmp_path, thumbnail_storage, caplog):  # noqa: F811
    path = tmp_path / "broken.png"
    path.write_bytes(b"definitely not an image")
    job_chain = ["s:10x10", "resize"]

    assert get_thumbnail(path, job_chain) == get_dummy_image_url(job_chain)
    assert error_records(caplog)[0].exc_info is not None


def test_shortcut_missing_source_without_traceback(thumbnail_storage, caplog):  # noqa: F811
    job_chain = ["s:10x10", "resize"]

    result = get_thumbnail(FakeFieldFile(SOURCE_NAME, CountingStorage()), job_chain)

    assert result == get_dummy_image_url(job_chain)
    [record] = error_records(caplog)
    assert record.exc_info is None


def test_image_field_url_error(source_storage, thumbnail_storage, caplog):  # noqa: F811
    """An error while building the thumbnail URL also gives the dummy."""

    error = ClientError("NoCredentials")

    with mock.patch.object(thumbnail_storage, "url", side_effect=error):
        result = IMAGE_FIELD.to_representation(FakeFieldFile(SOURCE_NAME, source_storage))

    assert result == get_dummy_image_url()
    assert error_records(caplog)[0].exc_info is not None
