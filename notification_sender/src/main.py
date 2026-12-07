import asyncio


from core.redis import redis_client
from core.bot import bot

from sender.services.message_sender import TelegramMessageSender


async def main():
    sender = TelegramMessageSender(
        redis_client=redis_client,
        bot=bot
    )

    await sender.receiving_message()


if __name__ == "__main__":
    asyncio.run(main())