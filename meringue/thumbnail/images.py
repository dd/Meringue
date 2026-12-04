import hashlib
import json
import logging
import mimetypes
from io import BytesIO
from pathlib import Path
from typing import Any
from typing import Final

from django.core.cache import BaseCache
from django.core.cache import caches
from django.core.files.storage import Storage

from PIL import Image

from meringue.conf import m_settings
from meringue.thumbnail import constants
from meringue.thumbnail.sources import ThumbnailSource
from meringue.thumbnail.sources import get_client_error_code
from meringue.thumbnail.storage import default_storage
from meringue.thumbnail.types import JobChainType

logger = logging.getLogger("meringue.thumbnail")


CACHE_KEY_PREFIX: Final[str] = "meringue:thumbnail"


def get_thumbnail_cache() -> BaseCache | None:
    """
    Returns the cache for thumbnail marks and locks or `None` if it is disabled
    (see `THUMBNAIL_CACHE`).
    """

    alias = m_settings.THUMBNAIL_CACHE

    if not alias:
        return None

    return caches[alias]


def is_operation_aborted(error: BaseException) -> bool:
    """
    Checks the S3 `OperationAborted` error (botocore `ClientError`) without importing botocore.
    """

    return get_client_error_code(error) == "OperationAborted"


class ThumbnailImage:
    """
    Thumbnail Image class.
    """

    def __init__(
        self,
        image_path: Path | ThumbnailSource | Any,
        job_chain: JobChainType,  # str  = "extra@1",
        out_format: str,
        image: Image,
        storage: Storage | None = None,
    ):
        """
        Attributes:
            image_path: Source image: a model `FieldFile` (any storage, including S3) or an
                absolute local path.
            job_chain: Thumbnail job chain.
            out_format: Output image format.
            image: Thumbnail PIL image (usually lazy, it is made only when the thumbnail is saved).
            storage: Thumbnail file storage.
        """

        self.source = ThumbnailSource.from_value(image_path)
        self.source_image_path = self.source.path
        self.job_chain = job_chain
        self.out_format = out_format
        self.image = image
        self.storage = storage or default_storage
        self._saved = None
        self.locked = False
        """
        The thumbnail is being made or written by another process (the lock in `THUMBNAIL_CACHE`
        is taken or S3 returned `OperationAborted`): the file may not exist yet.
        """

    @property
    def name(self) -> Path:
        """
        Relative path to thumbnail.

        We split the path into separate directories so as not to dump everything in one directory,
        which can be a problem with a large count of images.

        Returns:
            Thumbnail path.
        """

        filename = self.filename
        path = Path(filename[:2], filename[2:4], filename)
        return path

    @property
    def thumbnail_hash(self) -> str:
        """
        Calculates the thumbnail hash based on the job chain and source path.

        Returns:
            Thumbnail hash.
        """

        if getattr(self, "_thumbnail_hash", None) is None:
            params = [
                self.source.key,
                json.dumps(self.job_chain),
            ]
            salt = "|".join(params)
            self._thumbnail_hash = hashlib.md5(salt.encode()).hexdigest()  # noqa: S324

        return self._thumbnail_hash

    @property
    def file_extension(self) -> str:
        """
        Returns the file extension for the thumbnail.

        Returns:
            Thumbnail file extension.
        """

        return constants.EXTENSIONS_BY_FORMATS[self.out_format]

    @property
    def filename(self) -> str:
        """
        Returns the file name for the thumbnail.

        Returns:
            Thumbnail file name.
        """

        return f"{self.thumbnail_hash}{self.file_extension}"

    @property
    def path(self) -> Path:
        """Absolute path to thumbnail."""
        return self.storage.path(str(self.name))

    @property
    def url(self) -> str:
        """Url to thumbnail."""
        return self.storage.url(str(self.name))

    @property
    def is_supports_alpha(self) -> bool:
        """Returns the alpha channel support flag."""
        return self.out_format in constants.FORMATS_WITH_ALPHA_SUPPORT

    @property
    def mimetype(self) -> str:
        """
        Return thumbnail mimetype.

        Python mimetypes library doesn't know webp =(.

        Returns:
            Thumbnail mimetype.
        """

        if self.out_format == constants.FORMAT_WEBP:
            return "image/webp"

        guess_type = mimetypes.guess_type(self.filename)
        return guess_type[0]

    @property
    def cache_key(self) -> str:
        """
        Cache key of the "thumbnail is saved" mark.
        """

        return f"{CACHE_KEY_PREFIX}:saved:{self.name.as_posix()}"

    @property
    def lock_key(self) -> str:
        """
        Cache key of the thumbnail generation lock.
        """

        return f"{CACHE_KEY_PREFIX}:lock:{self.name.as_posix()}"

    @property
    def saved(self) -> bool:
        """
        Check saved thumbnail or not.

        With `THUMBNAIL_CACHE` the storage is checked only if there is no mark in the cache.

        Returns:
            Saved flag.
        """

        if self._saved is None:
            cache = get_thumbnail_cache()

            if cache is not None and cache.get(self.cache_key):
                self._saved = True

            else:
                self._saved = self.storage.exists(str(self.name))

                if self._saved and cache is not None:
                    self.mark_saved(cache)

        return self._saved

    def mark_saved(self, cache: BaseCache | None = None) -> None:
        if cache is None:
            cache = get_thumbnail_cache()

        if cache is not None:
            cache.set(self.cache_key, True, m_settings.THUMBNAIL_CACHE_TIMEOUT)

    def save(self, force=False, **kwargs):
        """
        Save image to storage.

        With `THUMBNAIL_CACHE` only one process makes a thumbnail: the lock is taken with
        `cache.add`, and the others return without making it (the thumbnail URL is the same, but
        the file may not exist yet, see [locked][meringue.thumbnail.images.ThumbnailImage.locked]).

        Several processes can write the same new thumbnail at the same time. S3 rejects parallel
        PUT of the same key with `OperationAborted`: the other process is already writing the same
        file, so it is logged as a warning.

        Attributes:
            force: Save even if the thumbnail is already saved.
            **kwargs: Pillow imamge save params.
        """

        if (not force) and self.saved:
            return

        cache = get_thumbnail_cache()

        lock_timeout = m_settings.THUMBNAIL_CACHE_LOCK_TIMEOUT
        if cache is not None and not cache.add(self.lock_key, True, lock_timeout):
            logger.debug("Thumbnail `%s` is being made by another process", self.name)
            self.locked = True
            return

        try:
            self._save(**kwargs)
        except Exception as error:
            if not is_operation_aborted(error):
                raise

            logger.warning("Thumbnail `%s` is being written by another process", self.name)
            self.locked = True
            return
        finally:
            if cache is not None:
                cache.delete(self.lock_key)

        self._saved = True
        self.mark_saved(cache)

    save.alters_data = True

    def _save(self, **kwargs):
        image = self.image.copy()

        if not self.is_supports_alpha:
            image = image.convert("RGB")

        params = {
            **m_settings.THUMBNAIL_SAVE_PARAMS_BY_FORMAT,
            **kwargs,
            "format": self.out_format,
        }

        tmp_image = BytesIO()
        image.save(tmp_image, **params)

        if m_settings.THUMBNAIL_IMAGE_OPTIMIZE_HANDLER:
            tmp_image.seek(0)
            tmp_image = m_settings.THUMBNAIL_IMAGE_OPTIMIZE_HANDLER(self, tmp_image)

        tmp_image.seek(0)
        self.storage.save(str(self.name), tmp_image)

    _save.alters_data = True


DefaultThumbnailImage: Final[type[ThumbnailImage]] = m_settings.THUMBNAIL_IMAGE_CLASS
