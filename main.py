from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message
from asyncio import run
from configs.config import BOT_TOKEN
from handlers.start import router as start_router
from requests import get
from osnova.marusya import get_wiki_fact_by_date
from handlers.infa import router as infa_router

async def main():
    bot = Bot(token = BOT_TOKEN)
    dp = Dispatcher()

    dp.include_router(start_router)
    dp.include_router(infa_router)


    print("[LOG] Запуск бота")
    await dp.start_polling(bot) #начинай отслеживать события в боте

run(main())


