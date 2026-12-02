"""
Thumbnails must touch the storages (S3 and alike) as little as possible.
"""

import logging
from collections import Counter
from io import BytesIO
from pathlib import Path
from unittest import mock

from django.core.cache import caches
from django.core.files.base import ContentFile
from django.core.files.storage import FileSystemStorage
from django.core.files.storage import Storage
from django.test import override_settings

import pytest

from PIL import Image

from meringue.thumbnail import sources
from meringue.thumbnail.drf_fields import MImageField
from meringue.thumbnail.drf_fields import MImageSetField
from meringue.thumbnail.generators import Thumbnailer
from meringue.thumbnail.images import ThumbnailImage
from meringue.thumbnail.images import get_thumbnail_cache
from meringue.thumbnail.sources import ThumbnailSource

SOURCE_NAME = "product/image.jpg"

THUMBNAIL_CACHE_SETTINGS = {
    "CACHES": {
        "default": {"BACKEND": "django.core.cache.backends.locmem.LocMemCache"},
        "thumbnails": {
            "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
            "LOCATION": "meringue-thumbnail-tests",
        },
    },
    "MERINGUE": {"THUMBNAIL_CACHE": "thumbnails"},
}


class CountingStorage(Storage):
    """In-memory storage that counts calls."""

    def __init__(self, files=None):
        self.files = dict(files or {})
        self.calls = Counter()

    def _open(self, name, mode="rb"):
        self.calls["open"] += 1
        if name not in self.files:
            raise FileNotFoundError(name)
        return ContentFile(self.files[name], name=name)

    def _save(self, name, content):
        self.calls["save"] += 1
        self.files[name] = content.read()
        return name

    def exists(self, name):
        self.calls["exists"] += 1
        return name in self.files

    def get_available_name(self, name, max_length=None):
        return name

    def url(self, name):
        return f"/thumbnail/{name}"


class FakeFieldFile:
    """Just what thumbnails need from a model `FieldFile`."""

    def __init__(self, name, storage):
        self.name = name
        self.storage = storage

    def __bool__(self):
        return bool(self.name)


class ClientError(Exception):
    """Looks like botocore `ClientError`."""

    def __init__(self, code):
        super().__init__(code)
        self.response = {"Error": {"Code": code}}


class FakeS3Storage(CountingStorage):
    """Looks like django-storages `S3Storage`: `open()` makes HEAD + GET."""

    __module__ = "storages.backends.s3"

    def __init__(self, files=None):
        super().__init__(files)
        self.bucket = mock.MagicMock()
        self.bucket.Object.side_effect = self._object

    def _clean_name(self, name):
        return name

    def _normalize_name(self, name):
        return f"media/{name}"

    def _object(self, key):
        self.calls["get"] += 1
        name = key.removeprefix("media/")
        obj = mock.MagicMock()
        if name in self.files:
            obj.get.return_value = {"Body": BytesIO(self.files[name])}
        else:
            obj.get.side_effect = ClientError("NoSuchKey")
        return obj

    def path(self, name):
        raise NotImplementedError


def make_jpeg():
    buffer = BytesIO()
    Image.new("RGB", (40, 30), "red").save(buffer, format="JPEG")
    return buffer.getvalue()


@pytest.fixture()
def source_storage():
    return CountingStorage({SOURCE_NAME: make_jpeg()})


@pytest.fixture()
def s3_source_storage():
    return FakeS3Storage({SOURCE_NAME: make_jpeg()})


@pytest.fixture()
def thumbnail_storage():
    storage = CountingStorage()
    with mock.patch("meringue.thumbnail.generators.default_storage", storage):
        yield storage


@pytest.fixture()
def thumbnail_cache():
    with override_settings(**THUMBNAIL_CACHE_SETTINGS):
        cache = caches["thumbnails"]
        cache.clear()
        yield cache
        cache.clear()


@pytest.fixture()
def counters():
    """Counts source decodes and thumbnail resizes."""

    with (
        mock.patch.object(sources.Image, "open", wraps=Image.open) as image_open,
        mock.patch.object(
            Thumbnailer,
            "make_thumbnail",
            autospec=True,
            side_effect=Thumbnailer.make_thumbnail,
        ) as make_thumbnail,
    ):
        yield {"decode": image_open, "make_thumbnail": make_thumbnail}


JOB_CHAINS = {
    1: ["s:10x10", "rm:cover", "resize", "crop"],
    2: ["s:20x20", "rm:cover", "resize", "crop"],
}


def render_thumbnails(source_storage):
    """2 sizes x 2 formats of one image with a fresh `FieldFile` (as in a new request)."""

    field_file = FakeFieldFile(SOURCE_NAME, source_storage)
    urls = []

    for job_chain in JOB_CHAINS.values():
        thumbnailer = Thumbnailer(field_file, job_chain=job_chain)
        urls.append(thumbnailer.get_thumbnail("JPEG").url)
        urls.append(thumbnailer.get_thumbnail("WEBP").url)

    return urls


def get_lock_key(field_file, job_chain=("resize",), out_format="PNG"):
    return ThumbnailImage(field_file, list(job_chain), out_format, image=None).lock_key


# NEW AND SAVED THUMBNAILS #########################################################################


def test_new_image_set_reads_and_decodes_source_once(source_storage, thumbnail_storage, counters):
    """2 sizes x 2 formats: one source read and decode, one resize per size."""

    urls = render_thumbnails(source_storage)

    assert len(set(urls)) == 4
    assert source_storage.calls == Counter({"open": 1})
    assert counters["decode"].call_count == 1
    assert counters["make_thumbnail"].call_count == 2
    assert thumbnail_storage.calls == Counter({"exists": 4, "save": 4})


def test_saved_image_set_does_not_read_source(source_storage, thumbnail_storage, counters):
    """The source is not even opened if all thumbnails are saved."""

    first_urls = render_thumbnails(source_storage)
    source_storage.calls.clear()
    thumbnail_storage.calls.clear()
    counters["decode"].reset_mock()
    counters["make_thumbnail"].reset_mock()

    urls = render_thumbnails(source_storage)

    assert urls == first_urls
    assert source_storage.calls == Counter()
    assert counters["decode"].call_count == 0
    assert counters["make_thumbnail"].call_count == 0
    assert thumbnail_storage.calls == Counter({"exists": 4})


def test_local_path_and_field_file_make_same_thumbnail(tmp_path):
    """Thumbnail names of local files do not depend on the way the source is passed."""

    path = tmp_path / SOURCE_NAME
    path.parent.mkdir(parents=True)
    path.write_bytes(make_jpeg())
    field_file = FakeFieldFile(SOURCE_NAME, FileSystemStorage(location=tmp_path))
    storage = CountingStorage()

    by_path = Thumbnailer(path, job_chain=["resize"], storage=storage).get_thumbnail("PNG")
    by_field = Thumbnailer(field_file, job_chain=["resize"], storage=storage).get_thumbnail("PNG")

    assert by_path.name == by_field.name
    assert storage.calls == Counter({"exists": 2, "save": 1})


# S3 ###############################################################################################


def test_s3_source_is_read_with_single_get(s3_source_storage, thumbnail_storage):
    urls = render_thumbnails(s3_source_storage)

    assert len(set(urls)) == 4
    assert s3_source_storage.calls == Counter({"get": 1})
    s3_source_storage.bucket.Object.assert_called_once_with(f"media/{SOURCE_NAME}")


def test_s3_thumbnail_hash_uses_name(s3_source_storage):
    assert ThumbnailSource(SOURCE_NAME, s3_source_storage).key == SOURCE_NAME


def test_s3_is_detected_without_importing_storages():
    """Only the class hierarchy is checked: other storages are read with `open()`."""

    class S3Subclass(FakeS3Storage):
        __module__ = "project.storages"

    assert sources.is_s3_storage_class(FakeS3Storage) is True
    assert sources.is_s3_storage_class(S3Subclass) is True
    assert sources.is_s3_storage_class(CountingStorage) is False
    assert sources.is_s3_storage_class(FileSystemStorage) is False


def test_operation_aborted_is_logged(source_storage, thumbnail_storage, caplog):
    field_file = FakeFieldFile(SOURCE_NAME, source_storage)
    thumbnailer = Thumbnailer(field_file, job_chain=["resize"])

    with (
        mock.patch.object(thumbnail_storage, "_save", side_effect=ClientError("OperationAborted")),
        caplog.at_level(logging.WARNING, logger="meringue.thumbnail"),
    ):
        thumbnail = thumbnailer.get_thumbnail("PNG")

    assert thumbnail.url == f"/thumbnail/{thumbnail.name}"
    assert thumbnail.locked is True
    assert "is being written by another process" in caplog.text


def test_other_storage_errors_are_raised(source_storage, thumbnail_storage):
    field_file = FakeFieldFile(SOURCE_NAME, source_storage)
    thumbnailer = Thumbnailer(field_file, job_chain=["resize"])

    with (
        mock.patch.object(thumbnail_storage, "_save", side_effect=ClientError("AccessDenied")),
        pytest.raises(ClientError),
    ):
        thumbnailer.get_thumbnail("PNG")


# CACHE ############################################################################################


def test_cache_is_disabled_by_default():
    assert get_thumbnail_cache() is None


def test_cached_image_set_does_not_touch_storages(
    source_storage,
    thumbnail_storage,
    thumbnail_cache,
):
    first_urls = render_thumbnails(source_storage)
    assert thumbnail_storage.calls == Counter({"exists": 4, "save": 4})
    source_storage.calls.clear()
    thumbnail_storage.calls.clear()

    urls = render_thumbnails(source_storage)

    assert urls == first_urls
    assert source_storage.calls == Counter()
    assert thumbnail_storage.calls == Counter()


def test_existing_thumbnails_are_marked_in_cache(
    source_storage,
    thumbnail_storage,
    thumbnail_cache,
):
    """Thumbnails made before the cache was enabled are checked in the storage only once."""

    with override_settings(MERINGUE={}):
        render_thumbnails(source_storage)
    thumbnail_storage.calls.clear()

    render_thumbnails(source_storage)
    render_thumbnails(source_storage)

    assert thumbnail_storage.calls == Counter({"exists": 4})


def test_locked_thumbnail_is_not_made(source_storage, thumbnail_storage, thumbnail_cache):
    """Another process makes the thumbnail: the source is not read, the URL is returned."""

    field_file = FakeFieldFile(SOURCE_NAME, source_storage)
    thumbnailer = Thumbnailer(field_file, job_chain=["resize"])
    lock_key = get_lock_key(field_file)
    thumbnail_cache.add(lock_key, True)

    thumbnail = thumbnailer.get_thumbnail("PNG")

    assert thumbnail.url == f"/thumbnail/{thumbnail.name}"
    assert thumbnail.saved is False
    assert thumbnail.locked is True
    assert source_storage.calls == Counter()
    assert thumbnail_storage.calls == Counter({"exists": 1})
    assert thumbnail_cache.get(lock_key) is True


def test_lock_is_released(source_storage, thumbnail_storage, thumbnail_cache):
    field_file = FakeFieldFile(SOURCE_NAME, source_storage)
    thumbnail = Thumbnailer(field_file, job_chain=["resize"]).get_thumbnail("PNG")

    assert thumbnail.saved is True
    assert thumbnail.locked is False
    assert thumbnail_cache.get(thumbnail.lock_key) is None
    assert thumbnail_cache.get(thumbnail.cache_key) is True


def test_lock_is_released_on_error(source_storage, thumbnail_storage, thumbnail_cache):
    field_file = FakeFieldFile(SOURCE_NAME, source_storage)
    thumbnailer = Thumbnailer(field_file, job_chain=["resize"])

    with (
        mock.patch.object(thumbnail_storage, "_save", side_effect=ClientError("AccessDenied")),
        pytest.raises(ClientError),
    ):
        thumbnailer.get_thumbnail("PNG")

    assert thumbnail_cache.get(get_lock_key(field_file)) is None


def test_path_source_requires_absolute_path():
    with pytest.raises(AttributeError):
        ThumbnailSource(Path("relative.png"))


# DRF FIELDS #######################################################################################


IMAGE_SET_FIELD = MImageSetField(size=(10, 10), dimensions=(1, 2))


def render_image_set(source_storage):
    """`to_representation` with a fresh `FieldFile` (as in a new request)."""

    return IMAGE_SET_FIELD.to_representation(FakeFieldFile(SOURCE_NAME, source_storage))


def get_urls(representation):
    return [url for item in representation for url in item["srcset"].split(", ")]


def test_image_set_field_reads_and_decodes_source_once(
    source_storage,
    thumbnail_storage,
    counters,
):
    """2 dimensions x 2 formats: one source read and decode, one resize per dimension."""

    urls = get_urls(render_image_set(source_storage))

    assert len(set(urls)) == 4
    assert source_storage.calls == Counter({"open": 1})
    assert counters["decode"].call_count == 1
    assert counters["make_thumbnail"].call_count == 2
    assert thumbnail_storage.calls == Counter({"exists": 4, "save": 4})

    source_storage.calls.clear()
    thumbnail_storage.calls.clear()
    assert get_urls(render_image_set(source_storage)) == urls
    assert source_storage.calls == Counter()
    assert thumbnail_storage.calls == Counter({"exists": 4})


def test_fields_of_one_field_file_share_source(source_storage, thumbnail_storage, counters):
    """Several serializer fields of one `FieldFile` read and decode the source once."""

    field_file = FakeFieldFile(SOURCE_NAME, source_storage)

    MImageField(size=(5, 5)).to_representation(field_file)
    IMAGE_SET_FIELD.to_representation(field_file)

    assert source_storage.calls == Counter({"open": 1})
    assert counters["decode"].call_count == 1
    assert thumbnail_storage.calls == Counter({"exists": 5, "save": 5})


def test_missing_source_returns_dummy(thumbnail_storage):
    result = render_image_set(CountingStorage())

    assert len(result) == 1
    assert "url" in result[0]
    assert thumbnail_storage.calls == Counter({"exists": 1})


def test_s3_missing_source_returns_dummy(thumbnail_storage):
    result = render_image_set(FakeS3Storage())

    assert len(result) == 1
    assert "url" in result[0]
