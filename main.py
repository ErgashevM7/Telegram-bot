# from aiogram import Dispatcher,Bot,F
# from aiogram.types import Message
# import logging
# from config import Bot_token
# import asyncio
# from aiogram.filters import CommandStart
# from states import Step
# from aiogram.fsm.context import FSMContext


# dp = Dispatcher()
# bot = Bot(token=Bot_token)
# logging.basicConfig(level=logging.INFO)


# @dp.message(CommandStart())
# async def BotStart(message:Message, state: FSMContext):
#     ism = message.from_user.full_name
#     await message.answer(f"Assalomu aleykum {ism}\nIsh joyi kerakmi?")


# @dp.message(F.text.title()=="Ha")
# async def Habot(message:Message, state : FSMContext):
#     await message.answer("Yoshingizni kiriting")
#     await state.update_data({"Ha":message.text})
#     await state.set_state(Step.qiziqish)

# @dp.message(F.text,Step.qiziqish)
# async def QiziqishBot(message: Message, state : FSMContext):
#     await message.answer("Boglanish uchun raqam kiriting")
#     xabar=message.text
#     await state.update_data({"Til": xabar})
#     await state.set_state(Step.til)

# @dp.message(F.text,Step.til)
# async def TilBot(message:Message, state: FSMContext):
#     xabar=message.text
#     data=await state.get_data()
#     ha=data.get("Ha")
#     til=data.get("Til")
#     await message.answer(f"Siz tanlagan malumotlar\n\nQiziqish: {ha}\nDasturlash tili: {til}\nFramework: {xabar}")
#     await state.clear()







# @dp.message(F.text.title()=="Yoq")
# async def Habot(message:Message):
#     await message.answer("Siz bilan boglanamiz")


# async def main():
#     await dp.start_polling(bot)

# if __name__=="__main__":
#     try:
#         asyncio.run(main())
#     except:
#         print("Tugadi")

from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
import logging
import asyncio
from config import Bot_token
from states import Step
from buttons import main_menu

logging.basicConfig(level=logging.INFO)
bot = Bot(token=Bot_token)
dp = Dispatcher()


@dp.message(CommandStart())
async def start(message:Message):
    await message.answer(
        "Assalomu alaykum Quyidagilardan birini tanlang",
        reply_markup=main_menu
    )



@dp.message(F.text == "Ish joyi kerak")
async def ishjoyi_bosildi(message: Message, state: FSMContext):
    await message.answer("Xodim ismingizni kiriting:")
    await state.set_state(Step.qiziqish)
# @dp.message(CommandStart())
# async def BotStart(message: Message, state: FSMContext):
#     ism = message.from_user.full_name
#     await message.answer(f"Assalomu alaykum {ism}\nDasturlashga qiziqasizmi?")

@dp.message(F.text,Step.qiziqish)
async def HaBot(message: Message, state: FSMContext):
    await message.answer("Qaysi dasturlash tilida ishlaysiz?")
    await state.update_data({"Qiziqish": message.text})
    await state.set_state(Step.til)


@dp.message(F.text, Step.til)
async def TilBot(message: Message, state: FSMContext):
    await message.answer("Frameworkingiz nomi nima?")
    await state.update_data({"Til": message.text})
    await state.set_state(Step.hudud)


@dp.message(F.text, Step.hudud)
async def HududBot(message: Message, state: FSMContext):
    await message.answer("Qaysi hududdansiz?")
    await state.update_data({"Hudud": message.text})
    await state.set_state(Step.narxi)


@dp.message(F.text, Step.narxi)
async def NarxiBot(message: Message, state: FSMContext):
    await message.answer("Xizmat narxingiz qancha?")
    await state.update_data({"Narxi": message.text})
    await state.set_state(Step.kasbi)


@dp.message(F.text, Step.kasbi)
async def KasbiBot(message: Message, state: FSMContext):
    await message.answer("Kasbingizni kiriting:")
    await state.update_data({"Kasbi": message.text})
    await state.set_state(Step.murojat_vaqti)


@dp.message(F.text, Step.murojat_vaqti)
async def MurojatVaqtiBot(message: Message, state: FSMContext):
    await state.update_data({"Murojat_vaqti": message.text})
    data = await state.get_data()

    qiziqish = data.get("Qiziqish")
    til = data.get("Til")
    hudud = data.get("Hudud")
    narxi = data.get("Narxi")
    kasbi = data.get("Kasbi")
    vaqt = data.get("Murojat_vaqti")

    await message.answer(
        f"Siz kiritgan ma'lumotlar:\n"
        f"Qiziqish: {qiziqish}\n"
        f"Til: {til}\n"
        f"Hudud: {hudud}\n"
        f"Narxi: {narxi}\n"
        f"Kasbi: {kasbi}\n"
        f"Murojat vaqti: {vaqt}"
    )

    await state.clear()


async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except:
        print("Tugadi")
