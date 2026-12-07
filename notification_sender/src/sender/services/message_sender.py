from aiogram import Bot
from redis.asyncio import Redis

from config import settings

from sender.services.redis_collector import redis_collector




QUEUE_NAME = "messages"
CHAT_ID = settings.user_chat_data.chat_id


class TelegramMessageSender:
    def __init__(
        self,
        redis_client: Redis,
        bot: Bot
    ):
        self.redis = redis_client
        self.bot = bot


    async def send_message(self, message: str) -> None:
        await self.bot.send_message(
            chat_id=CHAT_ID,
            text=message,
        )

    async def receiving_message(self) -> None:
        for message in redis_collector.collect_events():
            await self.send_message(message)