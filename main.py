import asyncio
from aiogram import types, Dispatcher, Bot, F
from aiogram.filters import CommandStart
from aiogram.utils.keyboard import ReplyKeyboardBuilder

bot = Bot(token="")

dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: types.message):
    await message.answer("Привет")
    
    builder = ReplyKeyboardBuilder()
    
    builder.add(types.KeyboardButton(text="ссылка на Colab от Google"))
    builder.add(types.KeyboardButton(text="Секреты C# римворлда"))
    builder.add(types.KeyboardButton(text="Римворлд факт"))
    builder.add(types.KeyboardButton(text="Секрет про жуков в RimWorld"))

    await message.answer("Нажми на кнопку ниже:", reply_markup=builder.as_markup(resize_keyboard=True))

@dp.message(F.text == "ссылка на Colab от Google")
async def handler(message: types.message):
    await message.answer("https://colab.research.google.com/")


@dp.message(F.text == "Секреты C# римворлда")
async def hau(message: types.message):
    await message.answer("Благодаря C#, моды для RimWorld могут менять игру до неузнаваемости. Моддеры используют библиотеку Harmony, которая буквально на лету врезается в официальный код игры и заменяет стандартные функции Тайнана Сильвестра на кастомные")

@dp.message(F.text == "Римворлд факт")
async def fact(message: types.message):
    await message.answer("Римволд написан на CS то есть на C#(сишарп)")

@dp.message(F.text == "Секрет про жуков в RimWorld")
async def secret(message: types.message):
    await message.answer("Жуки (инсектоиды) никогда не спавнятся в комнатах, где температура ниже -17°C. Профессиональные игроки специально морозят свои горные базы, чтобы спать спокойно без подземных атак")
    
async def main():
    await dp.start_polling(bot)
    
if __name__ == "__main__":
    await main()
