from aiogram.types import InlineKeyboardButton,InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

baza=[
    "https://st2.depositphotos.com/2001755/5408/i/450/depositphotos_54081723-Beautiful-nature-landscape.jpg"
    "https://t3.ftcdn.net/jpg/06/60/03/38/360_F_660033846_Jza3uMcaXkKA0q7wfspr6ldaLIXAyaH2.jpg"
    "https://thumbs.dreamstime.com/b/beautiful-rain-forest-ang-ka-nature-trail-doi-inthanon-national-park-thailand-36703721.jpg"
    "https://images.pexels.com/photos/417074/pexels-photo-417074.jpeg?cs=srgb&dl=pexels-souvenirpixels-417074.jpg&fm=jpg"
    "https://i.pinimg.com/236x/82/a7/a9/82a7a9aa7922f03877eca56dc3367074.jpg"

]


def Get_Page(raqam) -> InlineKeyboardMarkup:
    builder= InlineKeyboardBuilder()
    if raqam > 0:
        builder.add(InlineKeyboardButton(
            text="⬅️Oldingi",
            callback_data=f"page_{raqam - 1}"
        ))
    builder.add(InlineKeyboardButton(
        text=f"{raqam + 1}/{len(baza)}",
        callback_data="current_page"
    ))
    if raqam < len(baza) - 1:
        builder.add(InlineKeyboardButton(
            text="Keyingi⬅️",
            callback_data=f"page_{raqam + 1}"
        ))

    return builder.as_markup()