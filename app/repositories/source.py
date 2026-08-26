from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.source import Source


class SourceRepository:

    @staticmethod
    async def create(
        session: AsyncSession,
        source: Source,
    ) -> Source:

        session.add(source)

        await session.flush()
        await session.refresh(source)

        return source

    @staticmethod
    async def get_by_id_for_user(
        session: AsyncSession,
        user_id: int,
        source_id: int,
    ) -> Source | None:

        statement = select(Source).where(
            Source.id == source_id,
            Source.user_id == user_id,
        )

        result = await session.execute(statement)

        return result.scalar_one_or_none()

    @staticmethod
    async def list_for_user(
        session: AsyncSession,
        user_id: int,
    ) -> list[Source]:

        statement = (
            select(Source)
            .where(Source.user_id == user_id)
            .order_by(Source.created_at.desc())
        )

        result = await session.execute(statement)

        return list(result.scalars().all())

    @staticmethod
    async def get_by_id(
            session: AsyncSession,
            source_id: int,
    ) -> Source | None:
        statement = select(Source).where(
            Source.id == source_id,
        )

        result = await session.execute(statement)

        return result.scalar_one_or_none()