from pathlib import Path
from unittest import mock

import pytest

from django.test import override_settings

from meringue.thumbnail.shortcuts import _dummyimage
from meringue.thumbnail.dummy import get_dummy_image_url
from meringue.thumbnail.shortcuts import get_thumbnail


class TestDummyImage:
    @override_settings(DEBUG=True)
    def test_debug_extracts_size_from_job_chain(self):
        url = get_dummy_image_url(["s:100x200", "resize"])
        assert "100" in url
        assert "200" in url

    @override_settings(DEBUG=True)
    def test_debug_defaults_to_42x42(self):
        url = get_dummy_image_url(["resize"])
        assert "42" in url

    @override_settings(DEBUG=False, STATIC_URL="/static/")
    def test_production_returns_static(self):
        url = get_dummy_image_url(["s:100x200"])
        assert url == "/static/images/noise.png"


class TestDummyImageUrlSetting:
    @override_settings(DEBUG=False, STATIC_URL="/static/", MERINGUE={})
    def test_default_is_static_noise(self):
        assert get_dummy_image_url(["s:10x20"]) == "/static/images/noise.png"

    @override_settings(DEBUG=False, MERINGUE={"THUMBNAIL_DUMMYIMAGE_URL": "/img/no-image.svg"})
    def test_custom_url(self):
        assert get_dummy_image_url(["s:10x20"]) == "/img/no-image.svg"

    @override_settings(
        DEBUG=False,
        STATIC_URL="/cdn/",
        MERINGUE={"THUMBNAIL_DUMMYIMAGE_URL": "{static_url}img/no-image.svg"},
    )
    def test_static_url_placeholder(self):
        assert get_dummy_image_url() == "/cdn/img/no-image.svg"

    def test_static_url_is_read_on_call(self):
        with override_settings(DEBUG=False, STATIC_URL="/a/", MERINGUE={}):
            assert get_dummy_image_url() == "/a/images/noise.png"

        with override_settings(DEBUG=False, STATIC_URL="/b/", MERINGUE={}):
            assert get_dummy_image_url() == "/b/images/noise.png"

    @override_settings(
        DEBUG=False,
        MERINGUE={"THUMBNAIL_DUMMYIMAGE_URL": "https://cdn.test/{width}x{height}.png"},
    )
    def test_custom_url_with_size(self):
        assert get_dummy_image_url(["s:10x20", "resize"]) == "https://cdn.test/10x20.png"
        assert get_dummy_image_url() == "https://cdn.test/42x42.png"

    @override_settings(DEBUG=True, MERINGUE={"THUMBNAIL_DUMMYIMAGE_URL": "/img/no-image.svg"})
    def test_debug_uses_template(self):
        assert "dummyimage.com/10x20" in get_dummy_image_url(["s:10x20"])


class TestDummyImageModule:
    def test_shortcuts_reexport(self):
        from meringue.thumbnail import shortcuts

        assert shortcuts.get_dummy_image_url is get_dummy_image_url


class TestDeprecatedDummyImage:
    @override_settings(DEBUG=False, STATIC_URL="/static/")
    def test_alias_warns_and_returns_same_url(self):
        with pytest.warns(DeprecationWarning, match="get_dummy_image_url"):
            url = _dummyimage(["s:10x10"])

        assert url == get_dummy_image_url(["s:10x10"])

    @override_settings(DEBUG=True)
    def test_job_chain_is_optional(self):
        assert "42" in get_dummy_image_url()


class TestGetThumbnail:
    def test_returns_dummy_for_missing_file(self):
        path = Path("/nonexistent/image.png")
        result = get_thumbnail(path, ["s:100x100", "resize"])
        assert isinstance(result, str)

    def test_returns_url_for_existing_file(self, tmp_image_path):
        storage = mock.MagicMock()
        storage.path.return_value = Path("/tmp/nonexistent.png")
        storage.url.return_value = "/media/thumbnail/test.png"

        with mock.patch(
            "meringue.thumbnail.shortcuts.DefaultThumbnailer"
        ) as MockThumbnailer:
            mock_thumbnail = mock.MagicMock(locked=False)
            mock_thumbnail.url = "/media/thumbnail/test.png"
            MockThumbnailer.return_value.get_thumbnail.return_value = mock_thumbnail

            result = get_thumbnail(tmp_image_path, ["s:100x100", "resize"])
            assert result == "/media/thumbnail/test.png"
            MockThumbnailer.assert_called_once_with(tmp_image_path, job_chain=["s:100x100", "resize"])
