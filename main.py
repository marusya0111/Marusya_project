import asyncio
# from create_task import create_task_function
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
     #bot.send_message(id,text)

    dp.include_router(start_router)
    dp.include_router(infa_router)
    # asyncio.create_task(create_task_function(bot))

    print("[LOG] Запуск бота")
    await dp.start_polling(bot) #начинай отслеживать события в боте
if "__main__" == __name__:
    run(main())
    # f"{now.day}.{now.month}"
    #ugffrfru
