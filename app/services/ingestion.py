from sqlalchemy.ext.asyncio import AsyncSession

from app.models.ingestion import Ingestion
from app.repositories.ingestion import IngestionRepository
from app.repositories.user import UserRepository


class IngestionService:

    @staticmethod
    async def list_jobs(
        session: AsyncSession,
        user_id: int,
    ) -> list[Ingestion] | None:

        user = await UserRepository.get_by_id(
            session=session,
            user_id=user_id,
        )

        if user is None:
            return None

        return await IngestionRepository.list_for_user(
            session=session,
            user_id=user_id,
        )

    @staticmethod
    async def get_job(
        session: AsyncSession,
        user_id: int,
        job_id: int,
    ) -> Ingestion | None:

        return await IngestionRepository.get_by_id_for_user(
            session=session,
            user_id=user_id,
            job_id=job_id,
        )