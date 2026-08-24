from qdrant_client import AsyncQdrantClient
from qdrant_client.http.exceptions import (
    ResponseHandlingException,
    UnexpectedResponse,
)

from app.core.config import Settings


async def check_qdrant_connection(settings: Settings) -> bool:
    client = AsyncQdrantClient(
        host=settings.qdrant_host,
        port=settings.qdrant_http_port,
        timeout=5,
    )

    try:
        await client.get_collections()
        return True
    except (ResponseHandlingException, UnexpectedResponse):
        return False
    finally:
        await client.close()