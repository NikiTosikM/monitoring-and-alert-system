from redis import Redis

from config import settings


redis_client = Redis(**settings.redis.model_dump())
