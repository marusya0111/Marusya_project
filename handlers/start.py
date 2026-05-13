from aiogram import Router
from aiogram.filters import CommandStart,Command
from aiogram.types import Message
from keyboards import reply
from lexicons.lexicon_ru import START_TEXT
from requests import get
from keyboards.inline import start_keyboard
router = Router()

# @router.message(CommandStart())
# async def start_handler(message: Message):
#     print(f"[LOG] пользователь нажал кнопку start")
#     await message.answer(f"Привет {message.from_user.full_name}, этот бот тебе будет рассказывать о картинах,созданные в этот день")


# @router.message(Command(commands=["start"]))
# async def start_handler(message: Message):
#     print(f"[LOG] пользователь {message.from_user.id} нажал кнопку /start")
#     await message.answer(f"Привет {message.from_user.full_name}, этот бот тебе будет рассказывать о картинах,созданные в этот день")

@router.message(Command(commands="start"))
async def start_handler(message: Message):
    print(f"[LOG] пользователь {message.from_user.id} нажал команду start")
    await message.answer(
            text="С помощью кнопки *факт* ты сможешь получать рандоную информацию",
            reply_markup= start_keyboard
        )
#fff
