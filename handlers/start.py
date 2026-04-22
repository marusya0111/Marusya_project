from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message
from keyboards import reply
from lexicons.lexicon_ru import START_TEXT
router = Router()

@router.message(CommandStart())
async def start_handler(message: Message):
    await message.answer()