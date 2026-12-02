"""
Thumbnail source images.

The source image can be a local file (`Path`) or a file in any Django storage (a model `FieldFile`
or a name plus a storage). [ThumbnailSource][meringue.thumbnail.sources.ThumbnailSource] reads and
decodes it at most once, so all sizes and formats made from one source share a single download and
a single decode.
"""

import contextlib
import functools
from io import BytesIO
from pathlib import Path
from pathlib import PurePosixPath
from typing import Any
from typing import Final

from django.core.files.storage import Storage

from PIL import Image

from meringue.thumbnail.constants import FORMATS_BY_EXTENSIONS
from meringue.thumbnail.exceptions import WrongFormatError

SOURCE_ATTR: Final[str] = "_meringue_thumbnail_source"
"""
The attribute of a `FieldFile` where its
[ThumbnailSource][meringue.thumbnail.sources.ThumbnailSource] is kept.

One `FieldFile` is shared by all fields of a model instance during serialization, so all sizes and
formats of one image reuse a single download and a single decode.
"""

S3_STORAGE_MODULES: Final[frozenset[str]] = frozenset(
    {
        "storages.backends.s3",
        "storages.backends.s3boto3",
    }
)
"""
Modules of the django-storages S3 backends. The storage is checked by its class hierarchy, so
django-storages is never imported by meringue itself.
"""

S3_MISSING_KEY_CODES: Final[frozenset[str]] = frozenset({"NoSuchKey", "404"})


def get_client_error_code(error: BaseException) -> str | None:
    """
    Returns the error code of a botocore `ClientError` without importing botocore.

    Attributes:
        error: Any exception.

    Returns:
        Error code or `None`.
    """

    response = getattr(error, "response", None)

    if not isinstance(response, dict):
        return None

    return response.get("Error", {}).get("Code")


def is_s3_storage_class(storage_cls: type) -> bool:
    """
    Checks that the storage class is a django-storages S3 storage (or its subclass).
    """

    return any(cls.__module__ in S3_STORAGE_MODULES for cls in storage_cls.__mro__)


def read_s3_file(storage: Storage, name: str) -> bytes:
    """
    Reads an S3 object with a single GET request.

    `S3Storage.open()` sends a HEAD request (`obj.load()`) before the GET.

    Attributes:
        storage: django-storages S3 storage.
        name: File name in the storage.

    Raises:
        FileNotFoundError: There is no such object.

    Returns:
        File content.
    """

    clean_name = getattr(storage, "_clean_name", None)

    if clean_name is None:
        from storages.utils import clean_name  # noqa: PLC0415

    key = storage._normalize_name(clean_name(name))

    try:
        return storage.bucket.Object(key).get()["Body"].read()
    except Exception as error:
        if get_client_error_code(error) in S3_MISSING_KEY_CODES:
            raise FileNotFoundError(name) from error
        raise


class ThumbnailSource:
    """
    Source image of thumbnails.
    """

    def __init__(self, name: str | Path, storage: Storage | None = None):
        """
        Attributes:
            name: Absolute path to a local file (without storage) or file name in the storage.
            storage: Source file storage.

        Raises:
            AttributeError: Local path is not absolute.
        """

        if storage is None:
            name = Path(name)

            if not name.is_absolute():
                msg = "`image_path` must be absolute"
                raise AttributeError(msg, name="image_path")

        self.name = name
        self.storage = storage
        self._image = None

    @classmethod
    def from_value(cls, value: Any) -> "ThumbnailSource":
        """
        Makes a source from a `Path`, a `FieldFile` (or any object with `name` and `storage`
        attributes) or returns an existing source as is.

        The source of a `FieldFile` is cached on it.

        Attributes:
            value: Source image.

        Returns:
            Thumbnail source.
        """

        if isinstance(value, ThumbnailSource):
            return value

        if isinstance(value, (str, Path)):
            return cls(Path(value))

        source = getattr(value, SOURCE_ATTR, None)

        if source is None or source.name != value.name or source.storage is not value.storage:
            source = cls(value.name, value.storage)

            with contextlib.suppress(AttributeError):
                setattr(value, SOURCE_ATTR, source)

        return source

    @property
    def is_local(self) -> bool:
        return self.storage is None

    @functools.cached_property
    def path(self) -> Path | None:
        """
        Absolute path to the source file or `None` if the storage has no local paths.
        """

        if self.is_local:
            return self.name

        try:
            return Path(self.storage.path(self.name))
        except NotImplementedError:
            return None

    @property
    def key(self) -> str:
        """
        The source identifier used for the thumbnail hash.

        The absolute path for local files (so the thumbnails of the `Path` and of the `FieldFile`
        of the same file are the same) and the file name for remote storages.
        """

        path = self.path

        if path is not None:
            return path.as_posix()

        return PurePosixPath(self.name).as_posix()

    @property
    def format(self) -> str:
        """
        Image format of the source file, detected by its extension.

        Raises:
            WrongFormatError: The extension is not a supported image format.
        """

        extension = PurePosixPath(str(self.name)).suffix.lower()

        try:
            return FORMATS_BY_EXTENSIONS[extension]
        except KeyError:
            raise WrongFormatError(extension or str(self.name)) from None

    def exists(self) -> bool:
        if self.is_local:
            return self.name.exists()

        return self.storage.exists(self.name)

    def read(self) -> bytes:
        """
        Reads the source file with as few storage requests as possible.

        Raises:
            FileNotFoundError: The source file does not exist.

        Returns:
            File content.
        """

        if self.is_local:
            return self.name.read_bytes()

        if is_s3_storage_class(type(self.storage)):
            return read_s3_file(self.storage, self.name)

        with self.storage.open(self.name, "rb") as source_file:
            return source_file.read()

    @property
    def image(self) -> Image.Image:
        """
        Decoded RGBA source image. It is read and decoded only once.

        Thumbnail actions return new images and never change the source in place, so it is safe to
        share it.
        """

        if self._image is None:
            image = Image.open(BytesIO(self.read()))
            self._image = image.convert("RGBA")

        return self._image

    def __str__(self) -> str:
        return str(self.name)

    def __repr__(self) -> str:
        return f"<{type(self).__name__}: {self}>"
