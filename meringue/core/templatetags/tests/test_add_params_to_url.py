from django.template import Context
from django.template import Template


def render(template: str, **context) -> str:
    return Template("{% load meringue_base %}" + template).render(Context(context))


def test_params_as_str():
    """Add an encoded query string to a URL with existing params and a fragment."""
    result = render('{{ "https://example.com/?baz=qux#anchor"|add_params_to_url:"foo=bar"|safe }}')

    assert result == "https://example.com/?baz=qux&foo=bar#anchor"


def test_params_as_dict():
    """Add params from a dict in the context."""
    result = render("{{ url|add_params_to_url:params|safe }}", url="/page", params={"foo": "bar"})

    assert result == "/page?foo=bar"


def test_empty_params():
    """Leave the URL unchanged when params are empty."""
    result = render("{{ url|add_params_to_url:params }}", url="/page", params={})

    assert result == "/page"


def test_autoescape():
    """The result is escaped by default, so `&` becomes `&amp;` in HTML."""
    result = render('{{ "/page?a=1"|add_params_to_url:"b=2" }}')

    assert result == "/page?a=1&amp;b=2"
