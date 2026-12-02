import pytest

from meringue.api.utils import render_error_details


def test_render_unknown_error_type():
    """An error detail of an unsupported type raises TypeError."""
    with pytest.raises(TypeError, match="Unknown error type"):
        render_error_details(42)
