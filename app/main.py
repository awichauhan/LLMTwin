from fastapi import FastAPI

from app.api.routes.jobs import router as jobs_router
from app.api.routes.sources import router as sources_router
from app.api.routes.users import router as users_router


app = FastAPI(
    title="LLM Twin",
    version="0.1.0",
)


app.include_router(users_router)
app.include_router(sources_router)
app.include_router(jobs_router)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {
        "status": "healthy",
    }


