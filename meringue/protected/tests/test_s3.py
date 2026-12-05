"""
Protected files in a django-storages S3 storage with a mocked S3 (moto).

Skipped if `django-storages`, `boto3` or `moto` are not installed.
"""

from urllib.parse import parse_qs
from urllib.parse import urlsplit

from django.core.files.base import ContentFile
from django.test import Client
from django.test import override_settings

import pytest

from test_project.models import ProtectedModel

pytest.importorskip("storages")
boto3 = pytest.importorskip("boto3")
moto = pytest.importorskip("moto")

from storages.backends.s3 import S3Storage  # noqa: E402

BUCKET = "test-bucket"
CONTENT = b"protected content"


def make_storage(**options):
    return S3Storage(
        bucket_name=BUCKET,
        location="media",
        region_name="us-east-1",
        access_key="testing",
        secret_key="testing",  # noqa: S106
        **options,
    )


@pytest.fixture()
def s3(monkeypatch):
    monkeypatch.setenv("AWS_ACCESS_KEY_ID", "testing")
    monkeypatch.setenv("AWS_SECRET_ACCESS_KEY", "testing")
    monkeypatch.setenv("AWS_DEFAULT_REGION", "us-east-1")

    with moto.mock_aws():
        client = boto3.client("s3", region_name="us-east-1")
        client.create_bucket(Bucket=BUCKET)
        yield client


def use_storage(monkeypatch, storage):
    """The `file` and `image` fields of `ProtectedModel` use the storage."""

    for name in ("file", "image"):
        monkeypatch.setattr(ProtectedModel._meta.get_field(name), "storage", storage)


@pytest.fixture()
def signed_storage(s3, monkeypatch):
    storage = make_storage()  # `querystring_auth = True` by default
    use_storage(monkeypatch, storage)
    return storage


@pytest.fixture()
def public_storage(s3, monkeypatch):
    storage = make_storage(querystring_auth=False)
    use_storage(monkeypatch, storage)
    return storage


def create_instance():
    instance = ProtectedModel()
    instance.file.save("report.pdf", ContentFile(CONTENT), save=False)
    instance.image.save("photo.png", ContentFile(CONTENT), save=False)
    instance.save()
    return instance


@override_settings(MERINGUE={"PROTECTED_SERVE_WITH_NGINX": False})
@pytest.mark.django_db
def test_redirect_to_signed_url(mocked_has_perm_true, signed_storage):
    instance = create_instance()

    response = Client().get(instance.file.url)

    assert response.status_code == 302
    url = urlsplit(response["Location"])
    query = parse_qs(url.query)
    assert url.netloc == f"{BUCKET}.s3.amazonaws.com"
    assert url.path == f"/media/{instance.file.name}"
    assert "X-Amz-Signature" in query or "Signature" in query  # signature v4 or v2
    assert query["response-content-disposition"] == ["attachment; filename=report.pdf"]
    assert query["response-content-type"] == ["application/pdf"]


@override_settings(MERINGUE={"PROTECTED_SERVE_WITH_NGINX": False})
@pytest.mark.django_db
def test_signed_url_inline_disposition(mocked_has_perm_true, signed_storage):
    instance = create_instance()

    response = Client().get(instance.image.url)

    query = parse_qs(urlsplit(response["Location"]).query)
    assert query["response-content-disposition"] == ["inline; filename=photo.png"]
    assert query["response-content-type"] == ["image/png"]


@override_settings(MERINGUE={"PROTECTED_SERVE_WITH_NGINX": False})
@pytest.mark.django_db
def test_signed_url_downloads_file(mocked_has_perm_true, signed_storage, s3):
    """The signed URL is valid: S3 returns the file with the given headers."""

    instance = create_instance()

    location = Client().get(instance.file.url)["Location"]

    import requests  # noqa: PLC0415

    response = requests.get(location, timeout=5)
    assert response.status_code == 200
    assert response.content == CONTENT
    assert response.headers["Content-Disposition"] == "attachment; filename=report.pdf"


@override_settings(MERINGUE={"PROTECTED_SERVE_WITH_NGINX": False})
@pytest.mark.django_db
def test_public_storage_is_streamed(mocked_has_perm_true, public_storage):
    """Without signed URLs the file is not redirected to its public URL, but served by Django."""

    instance = create_instance()

    response = Client().get(instance.file.url)

    assert response.status_code == 200
    assert b"".join(response.streaming_content) == CONTENT
    assert response["Content-Disposition"] == 'attachment; filename="report.pdf"'


@override_settings(MERINGUE={"PROTECTED_SERVE_WITH_NGINX": True})
@pytest.mark.django_db
def test_nginx(mocked_has_perm_true, signed_storage):
    instance = create_instance()

    response = Client().get(instance.image.url)

    assert response.status_code == 200
    assert response["Content-Type"] == "image/png"
    assert response["Content-Disposition"] == "inline; filename=photo.png"
    assert response["X-Accel-Redirect"] == instance.image.original_url
