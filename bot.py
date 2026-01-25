from aiogram import Bot, Dispatcher, types
from aiogram.types import Message, InlineKeyboardMarkup, ReplyKeyboardMarkup
import asyncio
import os

from dotenv import load_dotenv, find_dotenv
from parse import check_excursions

load_dotenv(find_dotenv())
TOKEN = os.getenv("TOKEN")
API_URL = os.getenv("API_URL")

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(commands=['start'])
async def cmd_start(message: Message):
    await message.answer("Привет! Я бот для отслеживаний экскурсий на завод Haval)")

async def scheduled_check(): 
    while True: 
        if check_excursions(API_URL):
            await bot.send_message("Найдены экскурсии! Хотите получить информацию о них?")
            
async def main():
    asyncio.create_task(scheduled_check())
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())