from aiogram.types import CallbackQuery, Message
from keyboards.inline import infa_keyboard, podpiska_keyboard
from aiogram import F, Router
from aiogram.filters import Command
from datetime import datetime
from osnova.marusya import get_wiki_fact_by_date

router = Router()

@router.message(Command(commands="infa_about_bot"))
async def infa_about_bot_handler(message: Message):
    print(f"[LOG] пользователь {message.from_user.id} нажал команду infa_about_bot")
    await message.answer(
            text="Данная команда содержит в себе информацию о боте. Выберите, что хотите о нём узнать:",
            reply_markup= infa_keyboard
        )

@router.callback_query(F.data.startswith("bots_goal_button"))
async def answ_handler(callback: CallbackQuery):
    print(f"[LOG] пользователь {callback.from_user.id} нажал команду bots_goal_button ")
    await callback.message.answer(
            text = "Данный бот направлен на расширение твоего кругозора в мире искусства.\nОн будет тебе присылать произведения искусства, созданных в этот день.")

@router.callback_query(F.data.startswith("bots_sourсe_button"))
async def bots_source_button_handler(callback: CallbackQuery):
    print(f"[LOG] пользователь {callback.from_user.id} нажал команду  bots_sourсe_button ")
    await callback.message.answer(
        text="https://www.wikidata.org")

@router.message(Command(commands="subscription"))
async def subscription_handler(message: Message):
    print(f"[LOG] пользователь {message.from_user.id} нажал команду subscription  ")
    await message.answer(
            text="Нажми на кнопку *Подписка* чтобы бот присылал тебе информацию каждый день",
            reply_markup= podpiska_keyboard
        )
@router.callback_query(F.data.startswith("subscription_button"))
async def subscription_button_handler(callback: CallbackQuery):
    print(f"[LOG] пользователь {callback.from_user.id} нажал команду subscription  ")
    await callback.message.answer(
        text="Ты активировал/а кнопку подписки")
#gtg
@router.callback_query(F.data.startswith("start_button"))
async def start_button_handler(callback: CallbackQuery):
    print(f"[LOG] пользователь {callback.from_user.id} нажал команду start_button  ")
    now = datetime.now()
    text = get_wiki_fact_by_date(f"{now.day}.{now.month}")
    await callback.message.answer(
        text=text)
