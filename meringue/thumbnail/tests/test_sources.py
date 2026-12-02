from django.core.files.base import ContentFile
from django.core.files.storage import FileSystemStorage

import pytest

from meringue.thumbnail.exceptions import WrongFormatError
from meringue.thumbnail.sources import ThumbnailSource


def test_exists_local(tmp_path):
    """A local source exists only when the file is on disk."""
    file_path = tmp_path / "image.png"
    source = ThumbnailSource(file_path)

    assert source.exists() is False

    file_path.write_bytes(b"data")

    assert source.exists() is True


def test_exists_in_storage(tmp_path):
    """A storage source is checked through the storage."""
    storage = FileSystemStorage(location=tmp_path)
    source = ThumbnailSource("image.png", storage)

    assert source.exists() is False

    storage.save("image.png", ContentFile(b"data"))

    assert source.exists() is True


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("image.png", "PNG"),
        ("image.jpg", "JPEG"),
        ("image.jpeg", "JPEG"),
        ("IMAGE.JPG", "JPEG"),
        ("image.webp", "WEBP"),
        ("image.gif", "GIF"),
        ("dir.v2/image.png", "PNG"),
    ],
)
def test_format(tmp_path, name, expected):
    """The format is detected by the file extension, case-insensitively."""
    storage = FileSystemStorage(location=tmp_path)

    assert ThumbnailSource(name, storage).format == expected


@pytest.mark.parametrize("name", ["image.avif", "image"])
def test_unknown_format(tmp_path, name):
    """An unsupported or missing extension raises WrongFormatError."""
    storage = FileSystemStorage(location=tmp_path)

    with pytest.raises(WrongFormatError):
        ThumbnailSource(name, storage).format  # noqa: B018
