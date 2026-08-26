from celery import Celery

from app.core.config import get_settings


settings = get_settings()


broker_url = (
    f"redis://"
    f"{settings.redis_host}:"
    f"{settings.redis_port}/0"
)


celery_app = Celery(
    "llm_twin",
    broker=broker_url,
    include=[
        "app.tasks.ingestion",
    ],
)


celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,

    task_acks_late=True,
    worker_prefetch_multiplier=1,

    broker_connection_retry_on_startup=True,
)