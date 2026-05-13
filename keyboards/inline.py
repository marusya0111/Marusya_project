from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

bots_goal_button = InlineKeyboardButton(text = "Цель данного бота", callback_data="bots_goal_button")
bots_source_button = InlineKeyboardButton(text = "Откуда берётся информация о картинах", callback_data="bots_sourсe_button")

infa_keyboard = InlineKeyboardMarkup(inline_keyboard=[[bots_goal_button],[bots_source_button]])


subscription_button = InlineKeyboardButton(text = "*Подписка*", callback_data="subscription_button")
podpiska_keyboard = InlineKeyboardMarkup(inline_keyboard=[[subscription_button]])


start_button = InlineKeyboardButton(text = "*Факт*", callback_data="start_button")
start_keyboard = InlineKeyboardMarkup(inline_keyboard=[[start_button]])
#gg
