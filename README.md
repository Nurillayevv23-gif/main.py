from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

TOKEN = "7767504991:AAFTfSiktJ8ArtlSwMYZLQZrTmn_tLExdZs"

students = []
payments = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        ["O'quvchi qo'shish", "O'quvchilar ro'yxati"],
        ["To'lov qilish", "To'lovlar ro'yxati"]
    ]
    await update.message.reply_text(
        "O‘quv markaz botiga xush kelibsiz!",
        reply_markup=ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    )

async def add_student(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["adding_student"] = True
    await update.message.reply_text(
        "O‘quvchi ism va familiyasini kiriting:\n\n"
        "Misol: Ali Valiyev"
    )

async def save_student(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if context.user_data.get("adding_student"):
        full_name = update.message.text.strip()
        students.append(full_name)
        context.user_data["adding_student"] = False

        await update.message.reply_text(
            f"O‘quvchi qabul qilindi:\n {full_name}"
        )

async def show_students(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not students:
        await update.message.reply_text("O‘quvchilar ro‘yxati bo‘sh")
        return

    text = "O‘quvchilar ro‘yxati:\n\n"
    for i, s in enumerate(students, start=1):
        text += f"{i}. {s}\n"

    await update.message.reply_text(text)

async def payment_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["waiting_payment"] = True
    await update.message.reply_text(
        "To‘lov summasi: 800 000 so‘m\n\n"
        "Iltimos, to‘lov chekini yuboring"
    )

async def payment_check(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if context.user_data.get("waiting_payment"):
        user_name = update.message.from_user.full_name
        payments[user_name] = "800 000 so‘m"
        context.user_data["waiting_payment"] = False

        await update.message.reply_text(
            f"To‘lov qabul qilindi\n\n"
            f"To‘lovchi: {user_name}\n"
            f"Summa: 800 000 so‘m"
        )

async def show_payments(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not payments:
        await update.message.reply_text("To‘lovlar ro‘yxati bo‘sh")
        return

    text = "To‘lovlar ro‘yxati:\n\n"
    for i, (name, amount) in enumerate(payments.items(), start=1):
        text += f"{i}. {name} — {amount}\n"

    await update.message.reply_text(text)

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.Regex("^O'quvchi qo'shish$"), add_student))
    app.add_handler(MessageHandler(filters.Regex("^O'quvchilar ro'yxati$"), show_students))
    app.add_handler(MessageHandler(filters.Regex("^To'lov qilish$"), payment_start))
    app.add_handler(MessageHandler(filters.Regex("^To'lovlar ro'yxati$"), show_payments))

    app.add_handler(MessageHandler(filters.PHOTO | filters.Document.ALL, payment_check))

    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, save_student))

    print("Bot ishga tushdi...")
    app.run_polling()

if __name__ == "__main__":
    main()
