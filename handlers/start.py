from aiogram import Router
from aiogram.filters import CommandStart,Command
from aiogram.types import Message
from keyboards import reply
from lexicons.lexicon_ru import START_TEXT
from requests import get
router = Router()

@router.message(CommandStart())
async def start_handler(message: Message):
    await message.answer(f"привет {message.from_user.full_name}, этот бот тебе будет рассказывать о картинах,созданные в этот день")


@router.message(Command(commands=["facts"]))
async def get_fact(message: Message):
        print(f"[LOG] пользователь {message.from_user.id} нажал кнопку /facts")
        print(f"[LOG] запращиваю факт о картине")

        response = get("https://www.wikiart.org/en/App/GetApi")
        print(f"[LOG] получен результат со статусом {response.status_code} ")
        print(response)

        response_json = response.json()
        print(response_json["fact"])
        print(response_json)

        await message.answer(response_json["fact"])

@router.message(Command(commands=["start"]))
async def start_handler(message: Message):
    print(f"[LOG] пользователь {message.from_user.id} нажал кнпку /start")
    await message.answer(f"привет {message.from_user.full_name}, этот бот тебе будет рассказывать о картинах,созданные в этот день")
