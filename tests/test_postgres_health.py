from unittest.mock import AsyncMock, patch

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_postgres_health_when_available() -> None:
    with patch(
        "app.main.check_postgres_connection",
        new=AsyncMock(return_value=True),
    ):
        response = client.get("/health/postgres")

    assert response.status_code == 200
    assert response.json() == {
        "service": "postgres",
        "status": "healthy",
    }


def test_postgres_health_when_unavailable() -> None:
    with patch(
        "app.main.check_postgres_connection",
        new=AsyncMock(return_value=False),
    ):
        response = client.get("/health/postgres")

    assert response.status_code == 503
    assert response.json() == {
        "detail": "PostgreSQL is unavailable",
    }