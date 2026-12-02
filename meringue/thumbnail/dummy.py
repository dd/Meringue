"""
Dummy image returned instead of a thumbnail that can't be made or is not ready yet.
"""

import re

from django.conf import settings

from meringue.conf import m_settings
from meringue.thumbnail.types import JobChainType


def get_dummy_image_url(job_chain: JobChainType | None = None) -> str:
    """
    Returns the dummy image url used instead of a thumbnail that can't be made (an error, a missing
    source file) or is not ready yet (it is being made by another process).

    In `DEBUG` mode the dummy has the final size of the job chain
    (see `THUMBNAIL_DUMMYIMAGE_TEMPLATE`), otherwise `{STATIC_URL}images/noise.png` is returned.

    Attributes:
        job_chain: Thumbnail job chain (used to get the dummy size).

    Returns:
        Dummy image url.

    Examples:
        ```py
        from meringue.thumbnail.dummy import get_dummy_image_url

        get_dummy_image_url(["s:300x200", "resize"])
        ```
    """

    if settings.DEBUG:
        size = (42, 42)
        final_size = re.compile(r"s:(\d+)x(\d+)")
        for task in reversed(job_chain or []):
            try:
                size = final_size.search(task).groups()
                break
            except AttributeError:
                pass

        return m_settings.THUMBNAIL_DUMMYIMAGE_TEMPLATE.format(
            width=size[0],
            height=size[1],
        )

    return f"{settings.STATIC_URL}images/noise.png"
