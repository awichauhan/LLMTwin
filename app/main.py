from fastapi import FastAPI
from fastapi import FastAPI, HTTPException, status

from app.core.config import get_settings
from app.infrastructure.redis_client import check_redis_connection

app = FastAPI(
    title="LLM Twin",
    version="0.1.0",
)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "healthy"}

@app.get("/health/redis")
async def redis_health_check() -> dict[str, str]:
    settings = get_settings()
    is_healthy = await check_redis_connection(settings)

    if not is_healthy:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Redis is unavailable",
        )

    return {
        "service": "redis",
        "status": "healthy",
    }