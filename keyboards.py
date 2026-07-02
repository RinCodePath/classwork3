from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

def get_reply_keyboard():
    keyboard_buttons = [
        [KeyboardButton(text='хуй!'), KeyboardButton(text='Как хуй?')]
    ]
    return ReplyKeyboardMarkup(keyboard=keyboard_buttons, resize_keyboard=True)

def get_inline_keyboard():
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text='Нажми на хуй!', callback_data='button_pressed')]
    ])
    return keyboard