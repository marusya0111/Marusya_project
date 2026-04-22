from aiogram import Bot, Dispatcher
from asyncio import run
from configs.config import BOT_TOKEN
from handlers.start import router as start_router

from requests import get
get ("ссылка")


async def main():
    bot = Bot(token = BOT_TOKEN)
    dp = Dispatcher()

    dp.include_router(start_router)

    print("[LOG] Запуск бота")
    await dp.start_polling() #начинай отслеживать события в боте

run(main())

#найти api, методы; получить api
#+факт об изображении


#1 - кнопка start






