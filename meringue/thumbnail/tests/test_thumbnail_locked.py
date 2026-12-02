"""
While a thumbnail is being made by another process (the lock in `THUMBNAIL_CACHE` is taken or S3
returned `OperationAborted`), thumbnail fields and shortcuts return the dummy image by default:
the browser must not cache a URL of a file that does not exist yet.
"""

from unittest import mock

import pytest

from meringue.thumbnail.drf_fields import MImageField
from meringue.thumbnail.drf_fields import MImageSetField
from meringue.thumbnail.images import ThumbnailImage
from meringue.thumbnail.dummy import get_dummy_image_url
from meringue.thumbnail.shortcuts import get_thumbnail
from meringue.thumbnail.sources import ThumbnailSource
from meringue.thumbnail.tests.test_storage_access import SOURCE_NAME
from meringue.thumbnail.tests.test_storage_access import ClientError
from meringue.thumbnail.tests.test_storage_access import FakeFieldFile
from meringue.thumbnail.tests.test_storage_access import source_storage  # noqa: F401
from meringue.thumbnail.tests.test_storage_access import thumbnail_cache  # noqa: F401
from meringue.thumbnail.tests.test_storage_access import thumbnail_storage  # noqa: F401

JOB_CHAIN = ["s:10x10", "resize"]


def lock(cache, field_file, job_chain, out_format=None):
    out_format = out_format or ThumbnailSource.from_value(field_file).format
    cache.add(ThumbnailImage(field_file, job_chain, out_format, image=None).lock_key, True)


@pytest.fixture()
def field_file(source_storage):  # noqa: F811
    return FakeFieldFile(SOURCE_NAME, source_storage)


# MImageField ######################################################################################


def test_image_field_locked(field_file, thumbnail_storage, thumbnail_cache):  # noqa: F811
    field = MImageField(size=(10, 10))
    lock(thumbnail_cache, field_file, field.job_chain)

    assert field.to_representation(field_file) == get_dummy_image_url()
    assert thumbnail_storage.calls["save"] == 0


def test_image_field_locked_dummy_off(field_file, thumbnail_storage, thumbnail_cache):  # noqa: F811
    field = MImageField(size=(10, 10), locked_dummy=False)
    lock(thumbnail_cache, field_file, field.job_chain)

    assert field.to_representation(field_file).startswith("/thumbnail/")


def test_image_field_not_locked(field_file, thumbnail_storage, thumbnail_cache):  # noqa: F811
    assert MImageField(size=(10, 10)).to_representation(field_file).startswith("/thumbnail/")


def test_image_field_operation_aborted(field_file, thumbnail_storage):  # noqa: F811
    error = ClientError("OperationAborted")

    with mock.patch.object(thumbnail_storage, "_save", side_effect=error):
        result = MImageField(size=(10, 10)).to_representation(field_file)

    assert result == get_dummy_image_url()


# MImageSetField ###################################################################################


def test_image_set_field_one_thumbnail_locked(
    field_file,
    thumbnail_storage,  # noqa: F811
    thumbnail_cache,  # noqa: F811
):
    """Only 2x WebP is locked: the whole set is replaced by the dummy."""

    field = MImageSetField(size=(10, 10), dimensions=(1, 2))
    lock(thumbnail_cache, field_file, field.job_chains[2], "WEBP")

    result = field.to_representation(field_file)

    assert result == [{"url": get_dummy_image_url(field.job_chains[1]), "type": "image/png"}]


def test_image_set_field_locked_dummy_off(
    field_file,
    thumbnail_storage,  # noqa: F811
    thumbnail_cache,  # noqa: F811
):
    field = MImageSetField(size=(10, 10), dimensions=(1, 2), locked_dummy=False)
    lock(thumbnail_cache, field_file, field.job_chains[2], "WEBP")

    result = field.to_representation(field_file)

    assert len(result) == 2
    assert all("2x" in item["srcset"] for item in result)


# SHORTCUT #########################################################################################


def test_shortcut_locked(field_file, thumbnail_storage, thumbnail_cache):  # noqa: F811
    lock(thumbnail_cache, field_file, JOB_CHAIN, "PNG")

    assert get_thumbnail(field_file, JOB_CHAIN, "PNG") == get_dummy_image_url(JOB_CHAIN)


def test_shortcut_locked_dummy_off(field_file, thumbnail_storage, thumbnail_cache):  # noqa: F811
    lock(thumbnail_cache, field_file, JOB_CHAIN, "PNG")

    result = get_thumbnail(field_file, JOB_CHAIN, "PNG", locked_dummy=False)

    assert result.startswith("/thumbnail/")
