from redis.asyncio import Redis
from redis.exceptions import ConnectionError as RedisConnectionError

from app.core.config import Settings


async def check_redis_connection(settings: Settings) -> bool:
    client = Redis(
        host=settings.redis_host,
        port=settings.redis_port,
        decode_responses=True,
    )

    try:
        return bool(await client.ping())
    except RedisConnectionError:
        return False
    finally:
        await client.aclose()