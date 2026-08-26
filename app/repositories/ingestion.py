from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.ingestion import Ingestion


class IngestionRepository:

    @staticmethod
    async def create(
        session: AsyncSession,
        ingestion: Ingestion,
    ) -> Ingestion:

        session.add(ingestion)

        await session.flush()
        await session.refresh(ingestion)

        return ingestion

    @staticmethod
    async def get_by_id_for_user(
        session: AsyncSession,
        user_id: int,
        job_id: int,
    ) -> Ingestion | None:

        statement = select(Ingestion).where(
            Ingestion.id == job_id,
            Ingestion.user_id == user_id,
        )

        result = await session.execute(statement)

        return result.scalar_one_or_none()

    @staticmethod
    async def list_for_user(
        session: AsyncSession,
        user_id: int,
    ) -> list[Ingestion]:

        statement = (
            select(Ingestion)
            .where(Ingestion.user_id == user_id)
            .order_by(Ingestion.created_at.desc())
        )

        result = await session.execute(statement)

        return list(result.scalars().all())

    @staticmethod
    async def get_by_id(
            session: AsyncSession,
            job_id: int,
    ) -> Ingestion | None:
        statement = select(Ingestion).where(
            Ingestion.id == job_id,
        )

        result = await session.execute(statement)

        return result.scalar_one_or_none()