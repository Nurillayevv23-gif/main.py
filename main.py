import asyncio
import logging
import sys
import os

from aiogram import Bot, Dispatcher, F
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode, ChatAction
from aiogram.filters import Command, CommandStart
from aiogram.types import (
    Message,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)
from dotenv import load_dotenv

load_dotenv()
TOKEN = "7767504991:AAFTfSiktJ8ArtlSwMYZLQZrTmn_tLExdZs"

dp = Dispatcher()


def main_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="AI Javob", callback_data="ai")],
        [InlineKeyboardButton(text="Rasm yuborish", callback_data="send_photo")],
        [InlineKeyboardButton(text="Info", callback_data="info")]
    ])


# START komandasi
@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        f"Salom, {message.from_user.full_name}! \n"
        f"Quyidagi menyudan birini tanlang:",
        reply_markup=main_menu()
    )


# HELP komandasi
@dp.message(Command("help"))
async def help_cmd(message: Message):
    await message.answer(
        "📘 Buyruqlar:\n"
        "/start — Botni ishga tushirish\n"
        "/help — Yordam\n"
        "Oddiy matn yuboring — men sizga javob qaytaraman."
    )


# Inline tugma bosilganda
@dp.callback_query()
async def callbacks(call):
    if call.data == "ai":
        await call.message.answer("AI rejimiga xush kelibsiz!\nMatn yuboring.")
    elif call.data == "send_photo":
        await call.message.answer("Rasm yoki fayl yuboring — men uni saqlayman.")
    elif call.data == "info":
        await call.message.answer("Bu bot aiogram 3.12 da yozilgan.")
    await call.answer()


# AI uslubida matn javobi
@dp.message(F.text)
async def ai_chat(message: Message):
    await message.bot.send_chat_action(message.chat.id, ChatAction.TYPING)

    answer = (
        f" Siz yozdingiz: <b>{message.text}</b>\n\n"
        f" Mening javobim:\n"
        f"Siz bilan tanishganimdan hursandman"
    )

    await message.answer(answer)

# AI uslubida matn javobi
@dp.message(F.text)
async def ai_chat2(message: Message):
    await message.bot.send_chat_action(message.chat.id, ChatAction.TYPING)

    answer = (
        f" Siz yozdingiz: <b>{message.text}</b>\n\n"
        f" Mening javobim:\n"
        f"Siz bilan tanishganimdan hursandman"
    )

    await message.answer(answer)


# Rasm va fayllarni saqlash
@dp.message(F.photo | F.document)
async def save_file(message: Message):
    await message.bot.send_chat_action(message.chat.id, ChatAction.UPLOAD_PHOTO)

    os.makedirs("downloads", exist_ok=True)

    # Photo
    if message.photo:
        file_id = message.photo[-1].file_id
        file_name = f"downloads/photo_{file_id}.jpg"

    # Document
    else:
        file_id = message.document.file_id
        file_name = f"downloads/{message.document.file_name}"

    # Yuklab olish
    await message.bot.download(file_id, destination=file_name)

    await message.answer(f"Fayl saqlandi:\n<code>{file_name}</code>")


async def main():
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())
