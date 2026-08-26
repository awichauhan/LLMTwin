from typing import Annotated

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status,
)
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db_session
from app.schemas.source import SourceCreate, SourceRead
from app.services.source import SourceService


router = APIRouter(
    prefix="/users/{user_id}/sources",
    tags=["sources"],
)


@router.post(
    "",
    response_model=SourceRead,
    status_code=status.HTTP_201_CREATED,
)
async def create_source(
    user_id: int,
    data: SourceCreate,
    session: Annotated[
        AsyncSession,
        Depends(get_db_session),
    ],
) -> SourceRead:

    source = await SourceService.create_source(
        session=session,
        user_id=user_id,
        data=data,
    )

    if source is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    return SourceRead.model_validate(source)


@router.get(
    "",
    response_model=list[SourceRead],
)
async def list_sources(
    user_id: int,
    session: Annotated[
        AsyncSession,
        Depends(get_db_session),
    ],
) -> list[SourceRead]:

    sources = await SourceService.list_sources(
        session=session,
        user_id=user_id,
    )

    if sources is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    return [
        SourceRead.model_validate(source)
        for source in sources
    ]


@router.get(
    "/{source_id}",
    response_model=SourceRead,
)
async def get_source(
    user_id: int,
    source_id: int,
    session: Annotated[
        AsyncSession,
        Depends(get_db_session),
    ],
) -> SourceRead:

    source = await SourceService.get_source(
        session=session,
        user_id=user_id,
        source_id=source_id,
    )

    if source is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Source not found",
        )

    return SourceRead.model_validate(source)