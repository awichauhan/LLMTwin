from collections.abc import AsyncGenerator

from sqlalchemy import URL
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from app.core.config import get_settings


settings = get_settings()  # loading actual application settings (get_settings is cached function returned by Settings class)


database_url = URL.create(  # PostgreSQL URL;
    drivername="postgresql+asyncpg",
    username=settings.postgres_user,
    password=settings.postgres_password.get_secret_value(),
    host=settings.postgres_host,
    port=settings.postgres_port,
    database=settings.postgres_db,
# equivalent of postgresql+asyncpg://llm_twin:password@postgres:5432/llm_twin
)


engine = create_async_engine(  #reusable engine
    database_url,
    pool_pre_ping=True,
)


AsyncSessionLocal = async_sessionmaker(  #session creation factory
    bind=engine,   # which engine this session should use so bind
    class_=AsyncSession,
    expire_on_commit=False,
)

async def get_db_session() -> AsyncGenerator[AsyncSession, None]:  # type of value this function should return like list[int]
    # an asynchronous generator that yields AsyncSession objects
    async with AsyncSessionLocal() as session:  #actual session
        try:
            yield session  #this is a generator function; can pause and resume
        except Exception:
            await session.rollback()
            raise

"""
call get_db_session()
        ↓
create AsyncSession
        ↓
reach yield session
        ↓
PAUSE function
        ↓
give session to FastAPI
        ↓
FastAPI runs route
        ↓
resume this function
        ↓
cleanup / rollback if needed
"""

"""
POST /users arrives
       ↓
FastAPI sees:
Depends(get_db_session)
       ↓
get_db_session()
       ↓
AsyncSessionLocal creates session
       ↓
session is given to application code
       ↓
repository performs SQL
       ↓
request finishes
       ↓
session closes
"""