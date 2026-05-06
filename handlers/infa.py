from aiogram.types import CallbackQuery, Message
from keyboards.inline import infa_keyboard, podpiska_keyboard
from aiogram import F, Router
from aiogram.filters import Command
router = Router()

@router.message(Command(commands="infa_about_bot"))
async def infa_about_bot_handler(message: Message):
        await message.answer(
            text="Данная команда содержит в себе информацию о боте. Выберите, что хотите о нём узнать:",
            reply_markup= infa_keyboard
        )
@router.callback_query(F.data.startswith("bots_goal_button"))
async def answ_handler(callback: CallbackQuery):
        await callback.message.answer(
            text = "Данный бот направлен на расширение твоего кругозора в мире искусства.\nОн будет тебе присылать произведения искусства, созданных в этот день.")

@router.callback_query(F.data.startswith("bots_sourсe_button"))
async def bots_source_button_handler(callback: CallbackQuery):
    await callback.message.answer(
        text="https://www.wikidata.org")

@router.message(Command(commands="subscription"))
async def subscription_handler(message: Message):
        await message.answer(
            text="Нажми на кнопку *Подписка* чтобы бот присылал тебе информацию каждый день",
            reply_markup= podpiska_keyboard
        )
@router.callback_query(F.data.startswith("subscription_button"))
async def subscription_button_handler(callback: CallbackQuery):
    await callback.message.answer(
        text="Ты активировал/а кнопку подписки")
