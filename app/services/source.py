from sqlalchemy.ext.asyncio import AsyncSession

from app.models.ingestion import Ingestion
from app.models.source import Source
from app.repositories.ingestion import IngestionRepository
from app.repositories.source import SourceRepository
from app.repositories.user import UserRepository
from app.schemas.source import SourceCreate
from app.tasks.ingestion import process_ingestion

class SourceService:

    @staticmethod
    async def create_source(
        session: AsyncSession,
        user_id: int,
        data: SourceCreate,
    ) -> Source | None:

        user = await UserRepository.get_by_id(
            session=session,
            user_id=user_id,
        )

        if user is None:
            return None

        source = Source(
            user_id=user_id,
            filename=data.filename,
            content_type=data.content_type,
            storage_location=data.storage_location,
            checksum=data.checksum,
        )

        source = await SourceRepository.create(
            session=session,
            source=source,
        )

        ingestion = Ingestion(
            user_id=user_id,
            source_id=source.id,
        )

        ingestion = await IngestionRepository.create(
            session=session,
            ingestion=ingestion,
        )
        await session.commit()

        process_ingestion.delay(
            ingestion.id
        )

        return source

    @staticmethod
    async def list_sources(
        session: AsyncSession,
        user_id: int,
    ) -> list[Source] | None:

        user = await UserRepository.get_by_id(
            session=session,
            user_id=user_id,
        )

        if user is None:
            return None

        return await SourceRepository.list_for_user(
            session=session,
            user_id=user_id,
        )

    @staticmethod
    async def get_source(
        session: AsyncSession,
        user_id: int,
        source_id: int,
    ) -> Source | None:

        return await SourceRepository.get_by_id_for_user(
            session=session,
            user_id=user_id,
            source_id=source_id,
        )