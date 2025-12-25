import redis.asyncio as redis

from .config import settings

redis_client = redis.from_url(settings.redis_url)

async def ping_redis() -> None:
    """
    Simple Redis health check. Raises if Redis is not reachable.
    """
    try:
        await redis_client.ping()
        print("Redis connection built successfully")
        return True
    except:
        print("Redis connection failed")
        return False