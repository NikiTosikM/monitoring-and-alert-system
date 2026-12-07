import logging
from typing import Iterator

from redis.asyncio import Redis

from core.redis import redis_client


logger = logging.getLogger(__name__)


class RedisEventCollector:
    def __init__(self, redis_client_: Redis):
        self.redis_client = redis_client_
        self.channel = "metrics"

    def collect_events(self) -> Iterator[str]:
        pubsub = self.redis_client.pubsub()

        try:
            pubsub.subscribe(self.channel)

            for event in pubsub.listen():

                if event["type"] != "message":
                    continue

                message = event["data"]

                if not message:
                    continue

                yield message

        finally:
            pubsub.unsubscribe(self.channel)
            pubsub.close()


redis_collector = RedisEventCollector(redis_client)