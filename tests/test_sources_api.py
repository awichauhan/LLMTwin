from datetime import datetime, timezone
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch


NOW = datetime(2026, 8, 26, tzinfo=timezone.utc)


def make_source(
    source_id: int = 1,
    user_id: int = 1,
):
    return SimpleNamespace(
        id=source_id,
        user_id=user_id,
        filename="transformer_notes.txt",
        content_type="text/plain",
        storage_location="local://transformer_notes.txt",
        checksum="abc123",
        status="pending",
        created_at=NOW,
    )


def test_create_source_returns_201(client):
    source = make_source()

    with patch(
        "app.api.routes.sources.SourceService.create_source",
        new=AsyncMock(return_value=source),
    ):
        response = client.post(
            "/users/1/sources",
            json={
                "filename": "transformer_notes.txt",
                "content_type": "text/plain",
                "storage_location": "local://transformer_notes.txt",
                "checksum": "abc123",
            },
        )

    assert response.status_code == 201
    assert response.json()["id"] == 1
    assert response.json()["user_id"] == 1


def test_create_source_for_missing_user_returns_404(client):
    with patch(
        "app.api.routes.sources.SourceService.create_source",
        new=AsyncMock(return_value=None),
    ):
        response = client.post(
            "/users/999/sources",
            json={
                "filename": "test.txt",
                "content_type": "text/plain",
                "storage_location": "local://test.txt",
                "checksum": "abc123",
            },
        )

    assert response.status_code == 404
    assert response.json() == {
        "detail": "User not found"
    }


def test_list_sources_returns_200(client):
    sources = [
        make_source(1),
        make_source(2),
    ]

    with patch(
        "app.api.routes.sources.SourceService.list_sources",
        new=AsyncMock(return_value=sources),
    ):
        response = client.get("/users/1/sources")

    assert response.status_code == 200
    assert len(response.json()) == 2


def test_list_sources_for_missing_user_returns_404(client):
    with patch(
        "app.api.routes.sources.SourceService.list_sources",
        new=AsyncMock(return_value=None),
    ):
        response = client.get("/users/999/sources")

    assert response.status_code == 404


def test_get_source_returns_200(client):
    source = make_source()

    with patch(
        "app.api.routes.sources.SourceService.get_source",
        new=AsyncMock(return_value=source),
    ):
        response = client.get("/users/1/sources/1")

    assert response.status_code == 200
    assert response.json()["id"] == 1


def test_get_source_not_owned_or_missing_returns_404(client):
    with patch(
        "app.api.routes.sources.SourceService.get_source",
        new=AsyncMock(return_value=None),
    ):
        response = client.get("/users/2/sources/1")

    assert response.status_code == 404
    assert response.json() == {
        "detail": "Source not found"
    }