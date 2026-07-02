import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram import F

TOKEN = "8872510471:AAHwUnhQ2fK1Af-oFN-qWydyR0L1Acvm-fw"
bot = Bot(token=TOKEN)
dp = Dispatcher()

main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="Привет!"),
            KeyboardButton(text="Как дела?"),
            KeyboardButton(text="Пока!")
        ]
    ],
    resize_keyboard=True
)

@dp.message(F.text == "/start")
async def cmd_start(message: Message):
    await message.answer("Привет! Выбирай команду на клавиатуре:", reply_markup=main_keyboard)

@dp.message(F.text == "Пока!")
async def handle_goodbye(message: Message):
    await message.answer("До встречи!")

@dp.message(F.text == "Привет!")
async def handle_hello(message: Message):
    await message.answer("Привет! Рад слышать!")

@dp.message(F.text == "Как дела?")
async def handle_how_are_you(message: Message):
    await message.answer("У меня всё отлично, а у тебя?")

@dp.message()
async def noname(message: Message):
    await message.answer(f'Мне неизвестна эта команда: "{message.text}", используй команду /start для помощи')

async def main():
    print("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
