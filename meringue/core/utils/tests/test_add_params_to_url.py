from meringue.core.utils.urls import add_params_to_url


def test__simple_url():
    """
    Check add params to simple url
    """
    url = add_params_to_url("https://example.com/", {"foo": "bar"})
    assert url == "https://example.com/?foo=bar"


def test__url_without_domain():
    """
    Check add params to relative url
    """
    url = add_params_to_url("/relative_url", {"foo": "bar"})
    assert url == "/relative_url?foo=bar"


def test__url_with_any_protocol():
    """
    Check add params to url with any protocol
    """
    url = add_params_to_url("//example.com/", {"foo": "bar"})
    assert url == "//example.com/?foo=bar"


def test__url_without_protocol():
    """
    Check add params to url without protocol
    """
    url = add_params_to_url("example.com/", {"foo": "bar"})
    assert url == "example.com/?foo=bar"


def test__url_with_port():
    """
    Check add params to url with port
    """
    url = add_params_to_url("https://example.com:3000/", {"foo": "bar"})
    assert url == "https://example.com:3000/?foo=bar"


def test__url_with_fragment():
    """
    Check add params to url with fragment
    """
    url = add_params_to_url("https://example.com/#anchor", {"foo": "bar"})
    assert url == "https://example.com/?foo=bar#anchor"


def test__url_with_params():
    """
    Check add params to url with params
    """
    url = add_params_to_url("https://example.com/?baz=qux", {"foo": "bar"})
    assert url == "https://example.com/?baz=qux&foo=bar"


def test__url_with_same_param():
    """
    Check add param that already present in the url
    """
    url = add_params_to_url("https://example.com/?foo=baz", {"foo": "bar"})
    assert url == "https://example.com/?foo=baz&foo=bar"


def test__url_with_same_param_and_value():
    """
    Check add param that already present in the url with the same value
    """
    url = add_params_to_url("https://example.com/?foo=bar", {"foo": "bar"})
    assert url == "https://example.com/?foo=bar&foo=bar"


def test__add_many_params():
    """
    Check add many params
    """
    url = add_params_to_url("https://example.com/", {"foo": "bar", "baz": "qux"})
    assert url == "https://example.com/?foo=bar&baz=qux"


def test__params_as_str():
    """
    Check use params as str
    """
    url = add_params_to_url("https://example.com/", "foo=bar")
    assert url == "https://example.com/?foo=bar"


def test__empty_params():
    """
    Check that empty params leave the url unchanged
    """
    assert add_params_to_url("https://example.com/?baz=qux", {}) == "https://example.com/?baz=qux"
    assert add_params_to_url("https://example.com/?baz=qux", "") == "https://example.com/?baz=qux"


def test__params_are_encoded():
    """
    Check that dict values are url-encoded
    """
    url = add_params_to_url("https://example.com/", {"q": "a b&c"})
    assert url == "https://example.com/?q=a+b%26c"
