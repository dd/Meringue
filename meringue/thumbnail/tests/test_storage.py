from unittest import mock

from django.core.exceptions import ImproperlyConfigured
from django.core.files.storage import FileSystemStorage
from django.core.files.storage import Storage
from django.test import override_settings

import pytest

from meringue.conf import m_settings
from meringue.thumbnail import storage as thumbnail_storage
from meringue.thumbnail.storage import get_storage


class FakeS3Storage(Storage):
    """Like django-storages `S3Boto3Storage`: unknown options (`base_url`) are rejected."""

    __module__ = "storages.backends.s3boto3"
    default_location = ""

    def __init__(self, **settings):
        for name in settings:
            if name not in {"location", "bucket_name"}:
                msg = f"Invalid setting '{name}' for {type(self).__name__}"
                raise ImproperlyConfigured(msg)

        self.location = settings.get("location", self.default_location)
        self.bucket_name = settings.get("bucket_name")


class FakeS3MediaStorage(FakeS3Storage):
    """Project storage with its own default location (like `S3MediaStorage`)."""

    __module__ = "project.storages"
    default_location = "media"


FAKE_S3 = f"{__name__}.FakeS3Storage"
FAKE_S3_MEDIA = f"{__name__}.FakeS3MediaStorage"


def storages_setting(backend, **options):
    return {
        "default": {"BACKEND": backend, "OPTIONS": options},
        "staticfiles": {"BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage"},
    }


# DJANGO >= 4.2 (STORAGES) #########################################################################


def test_s3_storage_location_from_options():
    with override_settings(STORAGES=storages_setting(FAKE_S3, location="media", bucket_name="b")):
        storage = get_storage()

    assert isinstance(storage, FakeS3Storage)
    assert storage.location == "media/m/thumbnail"
    assert storage.bucket_name == "b"


def test_s3_storage_default_location_of_subclass():
    with override_settings(STORAGES=storages_setting(FAKE_S3_MEDIA)):
        storage = get_storage()

    assert isinstance(storage, FakeS3MediaStorage)
    assert storage.location == "media/m/thumbnail"


def test_s3_storage_without_location():
    with override_settings(STORAGES=storages_setting(FAKE_S3)):
        assert get_storage().location == "m/thumbnail"


def test_s3_storage_strips_slashes():
    with override_settings(STORAGES=storages_setting(FAKE_S3, location="/media/")):
        assert get_storage().location == "media/m/thumbnail"


def test_s3_storage_options_are_not_changed():
    setting = storages_setting(FAKE_S3, location="media")

    with override_settings(STORAGES=setting):
        get_storage()

    assert setting["default"]["OPTIONS"] == {"location": "media"}


def test_file_system_storage_is_not_changed(tmp_path):
    with override_settings(
        STORAGES=storages_setting("django.core.files.storage.FileSystemStorage"),
        MEDIA_ROOT=tmp_path,
    ):
        storage = get_storage()

    assert isinstance(storage, FileSystemStorage)


# DJANGO < 4.2 (DEFAULT_FILE_STORAGE) ##############################################################


@pytest.fixture()
def old_django():
    with mock.patch.object(thumbnail_storage.django, "VERSION", (4, 1, 0, "final", 0)):
        yield


def test_old_django_s3_storage(old_django):
    with override_settings(DEFAULT_FILE_STORAGE=FAKE_S3_MEDIA):
        storage = get_storage()

    assert isinstance(storage, FakeS3MediaStorage)
    assert storage.location == "media/m/thumbnail"


def test_old_django_file_system_storage(old_django):
    with override_settings(DEFAULT_FILE_STORAGE="django.core.files.storage.FileSystemStorage"):
        storage = get_storage()

    assert isinstance(storage, FileSystemStorage)
    assert storage.location == str(m_settings.THUMBNAIL_DIR)
    assert storage.base_url.rstrip("/") == m_settings.THUMBNAIL_URL.rstrip("/")


def test_thumbnail_subdir_from_settings(tmp_path):
    with override_settings(
        MEDIA_ROOT=tmp_path,
        MERINGUE={"THUMBNAIL_DIR": tmp_path / "thumbs"},
        STORAGES=storages_setting(FAKE_S3_MEDIA),
    ):
        assert get_storage().location == "media/thumbs"


def test_thumbnail_subdir_outside_media_root(tmp_path):
    with override_settings(
        MEDIA_ROOT=tmp_path / "media",
        MERINGUE={"THUMBNAIL_DIR": tmp_path / "elsewhere"},
        STORAGES=storages_setting(FAKE_S3_MEDIA),
    ):
        assert get_storage().location == "media/m/thumbnail"


class FakeS3NoneLocationStorage(FakeS3Storage):
    default_location = None


def test_s3_storage_none_location():
    with override_settings(STORAGES=storages_setting(f"{__name__}.FakeS3NoneLocationStorage")):
        assert get_storage().location == "m/thumbnail"
