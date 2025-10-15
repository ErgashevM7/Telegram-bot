import asyncio
import logging
from aiogram import Bot,Dispatcher,F
from aiogram.types import Message
from aiogram.filters import CommandStart
from config import Bot_token
from inline_buttons import baza,Get_Page

dp=Dispatcher()
bot=Bot(token=Bot_token)
logging.basicConfig(level=logging.INFO)

@dp.message(CommandStart())
async def StartBot (message: Message):
    await message.answer(f"Assalomu aleykum {message.from_user.full_name}")
    await message.reply_photo(
        photo=baza[0],
        caption="Rasmlar uchun",
        reply_markup=Get_Page(raqam=0)
    )




async def main():
    await dp.start_polling(bot)

if __name__=='__main__':
    try:
        asyncio.run(main())
    except:
        print("Tugadi")



