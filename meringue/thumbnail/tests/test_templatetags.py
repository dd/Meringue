from io import BytesIO
from pathlib import Path
from unittest.mock import patch

from django.core.files.base import ContentFile
from django.core.files.storage import FileSystemStorage
from django.core.files.storage import InMemoryStorage
from django.core.files.storage import Storage
from django.db import models
from django.db.models.fields.files import FieldFile
from django.template import Context
from django.template import Template

import pytest
from PIL import Image

from meringue.thumbnail.templatetags.m_thumbnails import thumbnail


class TestThumbnailFilter:
    @patch("meringue.thumbnail.templatetags.m_thumbnails.get_thumbnail")
    def test_passes_parsed_job_chain(self, mock_get_thumbnail):
        mock_get_thumbnail.return_value = "/media/thumb.png"

        result = thumbnail("/path/to/image.png", "s:100x100,resize,crop")

        mock_get_thumbnail.assert_called_once_with(
            file_path=Path("/path/to/image.png"),
            job_chain=["s:100x100", "resize", "crop"],
        )
        assert result == "/media/thumb.png"

    @patch("meringue.thumbnail.templatetags.m_thumbnails.get_thumbnail")
    def test_empty_args(self, mock_get_thumbnail):
        mock_get_thumbnail.return_value = "/media/thumb.png"

        thumbnail("/path/to/image.png")

        mock_get_thumbnail.assert_called_once_with(
            file_path=Path("/path/to/image.png"),
            job_chain=[""],
        )

    @patch("meringue.thumbnail.templatetags.m_thumbnails.get_thumbnail")
    def test_single_action(self, mock_get_thumbnail):
        mock_get_thumbnail.return_value = "/media/thumb.png"

        thumbnail("/path/to/image.png", "resize")

        mock_get_thumbnail.assert_called_once_with(
            file_path=Path("/path/to/image.png"),
            job_chain=["resize"],
        )

    @patch("meringue.thumbnail.templatetags.m_thumbnails.get_thumbnail")
    def test_complex_chain(self, mock_get_thumbnail):
        mock_get_thumbnail.return_value = "/media/thumb.png"

        thumbnail("/path/to/image.png", "s:600x400,rm:cover,resize,s:400x400,crop")

        mock_get_thumbnail.assert_called_once_with(
            file_path=Path("/path/to/image.png"),
            job_chain=["s:600x400", "rm:cover", "resize", "s:400x400", "crop"],
        )

    @patch("meringue.thumbnail.templatetags.m_thumbnails.get_thumbnail")
    def test_returns_get_thumbnail_result(self, mock_get_thumbnail):
        mock_get_thumbnail.return_value = "//dummyimage.com/42x42"

        result = thumbnail("/nonexistent.png", "s:100x100,resize")

        assert result == "//dummyimage.com/42x42"

    @patch("meringue.thumbnail.templatetags.m_thumbnails.get_thumbnail")
    def test_path_is_passed_as_is(self, mock_get_thumbnail):
        thumbnail(Path("/path/to/image.png"), "resize")

        mock_get_thumbnail.assert_called_once_with(
            file_path=Path("/path/to/image.png"),
            job_chain=["resize"],
        )

    @patch("meringue.thumbnail.templatetags.m_thumbnails.get_thumbnail")
    def test_field_file_is_passed_as_is(self, mock_get_thumbnail):
        """A `FieldFile` is not turned into a local path: it is read through its storage."""

        field_file = FieldFile(None, models.ImageField(storage=InMemoryStorage()), "photo.png")

        thumbnail(field_file, "resize")

        mock_get_thumbnail.assert_called_once_with(file_path=field_file, job_chain=["resize"])


class RemoteStorage(Storage):
    """A storage without local paths, like S3 (`path()` raises `NotImplementedError`)."""

    def __init__(self):
        self.files = {}

    def _save(self, name, content):
        self.files[name] = content.read()
        return name

    def _open(self, name, mode="rb"):
        return ContentFile(self.files[name], name=name)

    def exists(self, name):
        return name in self.files


class TestThumbnailFilterRemoteStorage:
    @pytest.fixture()
    def thumbnail_storage(self, tmp_path):
        storage = FileSystemStorage(location=tmp_path, base_url="/media/thumbnail/")

        with patch("meringue.thumbnail.generators.default_storage", storage):
            yield storage

    @pytest.fixture()
    def field_file(self, rgba_image):
        storage = RemoteStorage()
        content = BytesIO()
        rgba_image.save(content, format="PNG")
        name = storage.save("images/photo.png", ContentFile(content.getvalue()))

        return FieldFile(None, models.ImageField(storage=storage), name)

    def test_renders_thumbnail_of_field_file(self, field_file, thumbnail_storage):
        result = Template('{% load m_thumbnails %}{{ image|thumbnail:"s:50x50,resize" }}').render(
            Context({"image": field_file})
        )

        assert result.startswith("/media/thumbnail/")
        name = result.removeprefix("/media/thumbnail/")
        assert thumbnail_storage.exists(name)

        with thumbnail_storage.open(name) as thumbnail_file:
            assert max(Image.open(thumbnail_file).size) == 50
