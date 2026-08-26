from fastapi import FastAPI, HTTPException, status

from app.api.routes.users import router as users_router
from app.core.config import get_settings
from app.infrastructure.database import check_postgres_connection
from app.infrastructure.qdrant_client import check_qdrant_connection
from app.infrastructure.redis_client import check_redis_connection
from app.api.routes.jobs import router as jobs_router
from app.api.routes.sources import router as sources_router
from app.api.routes.users import router as users_router



app = FastAPI(
    title="LLM Twin",
    version="0.1.0",
)


app.include_router(users_router)
app.include_router(users_router)
app.include_router(sources_router)
app.include_router(jobs_router)

@app.get("/health")
def health_check() -> dict[str, str]:
    return {
        "status": "healthy",
    }


@app.get("/health/redis")
async def redis_health_check() -> dict[str, str]:
    settings = get_settings()

    is_healthy = await check_redis_connection(
        settings
    )

    if not is_healthy:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Redis is unavailable",
        )

    return {
        "service": "redis",
        "status": "healthy",
    }


@app.get("/health/postgres")
async def postgres_health_check() -> dict[str, str]:
    settings = get_settings()

    is_healthy = await check_postgres_connection(
        settings
    )

    if not is_healthy:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="PostgreSQL is unavailable",
        )

    return {
        "service": "postgres",
        "status": "healthy",
    }


@app.get("/health/qdrant")
async def qdrant_health_check() -> dict[str, str]:
    settings = get_settings()

    is_healthy = await check_qdrant_connection(
        settings
    )

    if not is_healthy:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Qdrant is unavailable",
        )

    return {
        "service": "qdrant",
        "status": "healthy",
    }