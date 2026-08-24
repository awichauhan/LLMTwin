from unittest.mock import AsyncMock, patch

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_qdrant_health_when_available() -> None:
    with patch(
        "app.main.check_qdrant_connection",
        new=AsyncMock(return_value=True),
    ):
        response = client.get("/health/qdrant")

    assert response.status_code == 200
    assert response.json() == {
        "service": "qdrant",
        "status": "healthy",
    }


def test_qdrant_health_when_unavailable() -> None:
    with patch(
        "app.main.check_qdrant_connection",
        new=AsyncMock(return_value=False),
    ):
        response = client.get("/health/qdrant")

    assert response.status_code == 503
    assert response.json() == {
        "detail": "Qdrant is unavailable",
    }