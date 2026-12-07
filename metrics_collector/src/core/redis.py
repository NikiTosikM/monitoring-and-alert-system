from redis import Redis
from redis.maint_notifications import MaintNotificationsConfig

from config import settings


redis_client = Redis(
    **settings.redis.model_dump(),
    maint_notifications_config=MaintNotificationsConfig(enabled=False)
)
