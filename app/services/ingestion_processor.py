from datetime import datetime, timezone

from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.ingestion import IngestionRepository
from app.repositories.source import SourceRepository


class IngestionProcessor:

    @staticmethod
    async def mark_processing(
        session: AsyncSession,
        job_id: int,
    ) -> bool:

        job = await IngestionRepository.get_by_id(
            session=session,
            job_id=job_id,
        )

        if job is None:
            return False

        # Idempotency guard:
        # only a pending job may begin processing.
        if job.status != "pending":
            return False

        source = await SourceRepository.get_by_id(
            session=session,
            source_id=job.source_id,
        )

        job.status = "processing"
        job.attempt_count += 1
        job.error_message = None
        job.completed_at = None

        if job.started_at is None:
            job.started_at = datetime.now(timezone.utc)

        if source is not None:
            source.status = "processing"

        await session.commit()

        return True

    @staticmethod
    async def mark_completed(
        session: AsyncSession,
        job_id: int,
    ) -> None:

        job = await IngestionRepository.get_by_id(
            session=session,
            job_id=job_id,
        )

        if job is None:
            return

        source = await SourceRepository.get_by_id(
            session=session,
            source_id=job.source_id,
        )

        job.status = "completed"
        job.error_message = None
        job.completed_at = datetime.now(timezone.utc)

        if source is not None:
            source.status = "completed"

        await session.commit()

    @staticmethod
    async def mark_pending_retry(
        session: AsyncSession,
        job_id: int,
        error_message: str,
    ) -> None:

        job = await IngestionRepository.get_by_id(
            session=session,
            job_id=job_id,
        )

        if job is None:
            return

        source = await SourceRepository.get_by_id(
            session=session,
            source_id=job.source_id,
        )

        job.status = "pending"
        job.error_message = error_message

        if source is not None:
            source.status = "pending"

        await session.commit()

    @staticmethod
    async def mark_failed(
        session: AsyncSession,
        job_id: int,
        error_message: str,
    ) -> None:

        job = await IngestionRepository.get_by_id(
            session=session,
            job_id=job_id,
        )

        if job is None:
            return

        source = await SourceRepository.get_by_id(
            session=session,
            source_id=job.source_id,
        )

        job.status = "failed"
        job.error_message = error_message
        job.completed_at = datetime.now(timezone.utc)

        if source is not None:
            source.status = "failed"

        await session.commit()