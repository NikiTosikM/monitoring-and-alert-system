from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

from config import settings


bot = Bot(token=settings.bot.token)
dp = Dispatcher(storage=MemoryStorage())