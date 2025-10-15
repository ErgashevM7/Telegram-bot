from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="Ustoz kerak"),
            KeyboardButton(text="Shogird kerak")
        ],
        [
            KeyboardButton(text="Sherik kerak"),
            KeyboardButton(text="Ish joyi kerak")
        ]
    ],
    resize_keyboard=True,
    input_field_placeholder="Tanlang"
)
