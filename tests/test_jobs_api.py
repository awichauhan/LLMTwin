from datetime import datetime, timezone
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch


NOW = datetime(2026, 8, 26, tzinfo=timezone.utc)


def make_job(
    job_id: int = 1,
    user_id: int = 1,
    source_id: int = 1,
):
    return SimpleNamespace(
        id=job_id,
        user_id=user_id,
        source_id=source_id,
        status="pending",
        attempt_count=0,
        error_message=None,
        started_at=None,
        completed_at=None,
        created_at=NOW,
    )


def test_list_jobs_returns_200(client):
    jobs = [
        make_job(1),
        make_job(2),
    ]

    with patch(
        "app.api.routes.jobs.IngestionService.list_jobs",
        new=AsyncMock(return_value=jobs),
    ):
        response = client.get("/users/1/jobs")

    assert response.status_code == 200
    assert len(response.json()) == 2
    assert response.json()[0]["status"] == "pending"


def test_list_jobs_for_missing_user_returns_404(client):
    with patch(
        "app.api.routes.jobs.IngestionService.list_jobs",
        new=AsyncMock(return_value=None),
    ):
        response = client.get("/users/999/jobs")

    assert response.status_code == 404
    assert response.json() == {
        "detail": "User not found"
    }


def test_get_job_returns_200(client):
    job = make_job()

    with patch(
        "app.api.routes.jobs.IngestionService.get_job",
        new=AsyncMock(return_value=job),
    ):
        response = client.get("/users/1/jobs/1")

    assert response.status_code == 200
    assert response.json()["id"] == 1
    assert response.json()["source_id"] == 1


def test_get_job_not_owned_or_missing_returns_404(client):
    with patch(
        "app.api.routes.jobs.IngestionService.get_job",
        new=AsyncMock(return_value=None),
    ):
        response = client.get("/users/2/jobs/1")

    assert response.status_code == 404
    assert response.json() == {
        "detail": "Job not found"
    }