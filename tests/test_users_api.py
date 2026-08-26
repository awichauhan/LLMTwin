from datetime import datetime, timezone
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

from app.services.user import UserAlreadyExistsError


NOW = datetime(2026, 8, 26, tzinfo=timezone.utc)


def make_user():
    return SimpleNamespace(
        id=1,
        email="awantika@example.com",
        display_name="Awantika",
        created_at=NOW,
        updated_at=NOW,
    )


def test_create_user_returns_201(client):
    user = make_user()

    with patch(
        "app.api.routes.users.UserService.create_user",
        new=AsyncMock(return_value=user),
    ):
        response = client.post(
            "/users",
            json={
                "email": "awantika@example.com",
                "display_name": "Awantika",
            },
        )

    assert response.status_code == 201
    assert response.json()["id"] == 1
    assert response.json()["email"] == "awantika@example.com"


def test_create_duplicate_user_returns_409(client):
    with patch(
        "app.api.routes.users.UserService.create_user",
        new=AsyncMock(
            side_effect=UserAlreadyExistsError(
                "User with email awantika@example.com already exists"
            )
        ),
    ):
        response = client.post(
            "/users",
            json={
                "email": "awantika@example.com",
                "display_name": "Awantika",
            },
        )

    assert response.status_code == 409
    assert response.json() == {
        "detail": "User with email awantika@example.com already exists"
    }


def test_get_user_returns_200(client):
    user = make_user()

    with patch(
        "app.api.routes.users.UserService.get_user",
        new=AsyncMock(return_value=user),
    ):
        response = client.get("/users/1")

    assert response.status_code == 200
    assert response.json()["id"] == 1


def test_get_missing_user_returns_404(client):
    with patch(
        "app.api.routes.users.UserService.get_user",
        new=AsyncMock(return_value=None),
    ):
        response = client.get("/users/999")

    assert response.status_code == 404
    assert response.json() == {
        "detail": "User not found"
    }


def test_create_user_with_missing_field_returns_422(client):
    response = client.post(
        "/users",
        json={
            "email": "awantika@example.com",
        },
    )

    assert response.status_code == 422