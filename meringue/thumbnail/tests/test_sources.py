from django.core.files.base import ContentFile
from django.core.files.storage import FileSystemStorage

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
