from typing import Annotated

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status,
)
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db_session
from app.schemas.ingestion import IngestionRead
from app.services.ingestion import IngestionService


router = APIRouter(
    prefix="/users/{user_id}/jobs",
    tags=["jobs"],
)


@router.get(
    "",
    response_model=list[IngestionRead],
)
async def list_jobs(
    user_id: int,
    session: Annotated[
        AsyncSession,
        Depends(get_db_session),
    ],
) -> list[IngestionRead]:

    jobs = await IngestionService.list_jobs(
        session=session,
        user_id=user_id,
    )

    if jobs is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    return [
        IngestionRead.model_validate(job)
        for job in jobs
    ]


@router.get(
    "/{job_id}",
    response_model=IngestionRead,
)
async def get_job(
    user_id: int,
    job_id: int,
    session: Annotated[
        AsyncSession,
        Depends(get_db_session),
    ],
) -> IngestionRead:

    job = await IngestionService.get_job(
        session=session,
        user_id=user_id,
        job_id=job_id,
    )

    if job is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    return IngestionRead.model_validate(job)