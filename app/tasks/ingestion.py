import asyncio

from app.db.worker_session import get_worker_db_session
from app.services.ingestion_processor import IngestionProcessor
from app.worker.celery_app import celery_app


async def start_ingestion(job_id: int) -> bool:

    async with get_worker_db_session() as session:
        return await IngestionProcessor.mark_processing(
            session=session,
            job_id=job_id,
        )


async def complete_ingestion(job_id: int) -> None:

    async with get_worker_db_session() as session:
        await IngestionProcessor.mark_completed(
            session=session,
            job_id=job_id,
        )


async def prepare_retry(
    job_id: int,
    error_message: str,
) -> None:

    async with get_worker_db_session() as session:
        await IngestionProcessor.mark_pending_retry(
            session=session,
            job_id=job_id,
            error_message=error_message,
        )


async def fail_ingestion(
    job_id: int,
    error_message: str,
) -> None:

    async with get_worker_db_session() as session:
        await IngestionProcessor.mark_failed(
            session=session,
            job_id=job_id,
            error_message=error_message,
        )


async def perform_background_work() -> None:

    # Sprint 2 placeholder.
    # Sprint 3 will replace this with:
    # load → parse → chunk → embed → index

    await asyncio.sleep(5)


@celery_app.task(
    bind=True,
    name="ingestion.process",
    max_retries=3,
)
def process_ingestion(
    self,
    job_id: int,
) -> str:

    try:
        should_process = asyncio.run(
            start_ingestion(job_id)
        )

        if not should_process:
            return "job missing or already completed"

        asyncio.run(
            perform_background_work()
        )

        asyncio.run(
            complete_ingestion(job_id)
        )

        return "completed"

    except Exception as exc:

        error_message = str(exc)

        if self.request.retries >= self.max_retries:

            asyncio.run(
                fail_ingestion(
                    job_id=job_id,
                    error_message=error_message,
                )
            )

            raise

        asyncio.run(
            prepare_retry(
                job_id=job_id,
                error_message=error_message,
            )
        )

        countdown = 2 ** (
            self.request.retries + 1
        )

        raise self.retry(
            exc=exc,
            countdown=countdown,
        )