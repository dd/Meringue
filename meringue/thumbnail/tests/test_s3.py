"""
Thumbnails with a real django-storages S3 storage and a mocked S3 (moto).

Skipped if `django-storages`, `boto3` or `moto` are not installed.
"""

from io import BytesIO
from unittest.mock import patch

from django.core.files.base import ContentFile
from django.db import models
from django.db.models.fields.files import FieldFile
from django.template import Context
from django.template import Template
from django.test import override_settings

import pytest
from PIL import Image

from meringue.thumbnail.shortcuts import get_thumbnail
from meringue.thumbnail.storage import get_storage

pytest.importorskip("storages")
boto3 = pytest.importorskip("boto3")
moto = pytest.importorskip("moto")

from storages.backends.s3 import S3Storage  # noqa: E402

BUCKET = "test-bucket"
STORAGE_OPTIONS = {
    "bucket_name": BUCKET,
    "location": "media",
    "region_name": "us-east-1",
    "access_key": "testing",
    "secret_key": "testing",
    "querystring_auth": False,
}


@pytest.fixture()
def s3(monkeypatch):
    """Mocked S3 with an empty bucket. The default storage is S3."""

    monkeypatch.setenv("AWS_ACCESS_KEY_ID", "testing")
    monkeypatch.setenv("AWS_SECRET_ACCESS_KEY", "testing")
    monkeypatch.setenv("AWS_DEFAULT_REGION", "us-east-1")

    storages = {
        "default": {"BACKEND": "storages.backends.s3.S3Storage", "OPTIONS": STORAGE_OPTIONS},
        "staticfiles": {"BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage"},
    }

    with moto.mock_aws(), override_settings(STORAGES=storages):
        client = boto3.client("s3", region_name="us-east-1")
        client.create_bucket(Bucket=BUCKET)
        yield client


@pytest.fixture()
def thumbnail_storage(s3):
    """Thumbnail storage made by `get_storage()` from the S3 default storage."""

    storage = get_storage()

    with patch("meringue.thumbnail.generators.default_storage", storage):
        yield storage


@pytest.fixture()
def field_file(s3, rgba_image):
    """`FieldFile` of a PNG image in S3 (`media/images/photo.png`)."""

    storage = S3Storage(**STORAGE_OPTIONS)
    content = BytesIO()
    rgba_image.save(content, format="PNG")
    name = storage.save("images/photo.png", ContentFile(content.getvalue()))

    return FieldFile(None, models.ImageField(storage=storage), name)


def bucket_keys(s3):
    return {item["Key"] for item in s3.list_objects_v2(Bucket=BUCKET).get("Contents", [])}


def test_get_storage_returns_s3_storage(thumbnail_storage):
    assert isinstance(thumbnail_storage, S3Storage)
    assert thumbnail_storage.bucket_name == BUCKET
    assert thumbnail_storage.location == "media/m/thumbnail"


def test_thumbnail_is_saved_to_s3(s3, field_file, thumbnail_storage):
    url = get_thumbnail(field_file, ["s:50x50", "resize"])

    keys = bucket_keys(s3) - {"media/images/photo.png"}
    assert len(keys) == 1
    key = keys.pop()
    assert key.startswith("media/m/thumbnail/")
    assert key.endswith(".png")
    assert url == f"https://{BUCKET}.s3.amazonaws.com/{key}"

    body = s3.get_object(Bucket=BUCKET, Key=key)["Body"].read()
    assert max(Image.open(BytesIO(body)).size) == 50


def test_saved_thumbnail_is_reused(s3, field_file, thumbnail_storage):
    first_url = get_thumbnail(field_file, ["s:50x50", "resize"])

    with patch("meringue.thumbnail.sources.ThumbnailSource.read") as read:
        second_url = get_thumbnail(field_file, ["s:50x50", "resize"])

    assert second_url == first_url
    read.assert_not_called()
    assert len(bucket_keys(s3)) == 2  # the source and one thumbnail


def test_template_filter(s3, field_file, thumbnail_storage):
    template = Template('{% load m_thumbnails %}{{ image|thumbnail:"s:50x50,resize" }}')
    url = template.render(Context({"image": field_file}))

    assert url.startswith(f"https://{BUCKET}.s3.amazonaws.com/media/m/thumbnail/")


def test_missing_source_returns_dummy(s3, thumbnail_storage):
    storage = S3Storage(**STORAGE_OPTIONS)
    missing = FieldFile(None, models.ImageField(storage=storage), "images/missing.png")

    url = get_thumbnail(missing, ["s:50x50", "resize"])

    assert "dummyimage" in url or "noise" in url
    assert bucket_keys(s3) == set()
