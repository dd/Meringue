import logging
import warnings
from pathlib import Path
from typing import Any

from meringue.conf import m_settings
from meringue.thumbnail.dummy import get_dummy_image_url
from meringue.thumbnail.generators import DefaultThumbnailer
from meringue.thumbnail.generators import Thumbnailer
from meringue.thumbnail.sources import ThumbnailSource
from meringue.thumbnail.types import JobChainType

logger = logging.getLogger("meringue.thumbnail")

__all__ = [
    "get_dummy_image_url",  # re-exported from `meringue.thumbnail.dummy`
    "get_thumbnail",
]


def _dummyimage(job_chain: JobChainType | None = None) -> str:
    """
    Deprecated alias of [get_dummy_image_url][meringue.thumbnail.dummy.get_dummy_image_url].
    """

    warnings.warn(
        "`_dummyimage` is deprecated, use `meringue.thumbnail.dummy.get_dummy_image_url`.",
        DeprecationWarning,
        stacklevel=2,
    )
    return get_dummy_image_url(job_chain)


def get_thumbnail(
    file_path: Path | ThumbnailSource | Any,
    job_chain: JobChainType,
    out_format: str = m_settings.THUMBNAIL_DEFAULT_FORMAT,
    locked_dummy: bool = True,
    **kwargs,
) -> str:
    """
    Shortcut to make single image preview

    Attributes:
        file_path: Source image: a model `FieldFile` (any storage, including S3) or an
            absolute local path.
        job_chain: Thumbnail job chain.
        format: Output image format.
        locked_dummy: Return the dummy image url instead of the thumbnail url while the thumbnail
            is being made by another process (the file may not exist yet).
        **kwargs: Output image save extra params.

    Returns:
        Thumbnail url or the dummy image url if the thumbnail can't be made (the error is logged).
    """

    if isinstance(file_path, Path) and not file_path.exists():
        logger.error("File `%s` not found.", file_path)
        return get_dummy_image_url(job_chain)

    source_name = getattr(file_path, "name", file_path)

    try:
        thumbnailer = DefaultThumbnailer(file_path, job_chain=job_chain)
        thumbnail = thumbnailer.get_thumbnail(out_format, **kwargs)

        if thumbnail.locked and locked_dummy:
            return get_dummy_image_url(job_chain)

        return thumbnail.url

    except FileNotFoundError:
        logger.error("File `%s` not found.", source_name)
        return get_dummy_image_url(job_chain)

    except Exception:
        # one broken image must not break the whole page
        logger.exception("Failed to make a thumbnail for image `%s`", source_name)
        return get_dummy_image_url(job_chain)
