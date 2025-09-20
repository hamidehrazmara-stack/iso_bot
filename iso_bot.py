from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# 🔹 سوالات مورد نیاز
questions = [
    {"key": "title", "question": "📌 اسم روش اجرایی رو وارد کن:"},
    {"key": "scope", "question": "📌 حوزه کاربرد روش اجرایی رو توضیح بده:"},
    {"key": "responsible", "question": "📌 مسئول اجرای این روش کیه؟"},
    {"key": "steps", "question": "📌 مراحل اجرای این روش رو مرحله به مرحله بنویس:"},
    {"key": "documents", "question": "📌 چه مدارکی باید نگهداری بشه؟"}
]

# 🔹 دیکشنری برای ذخیره وضعیت کاربران
user_data = {}

# -------------------------------
# دستور start
# -------------------------------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    user_data[user_id] = {"step": 0, "answers": {}}  # شروع از مرحله صفر
    await update.message.reply_text("سلام! 👋 بیا با هم یک روش اجرایی بسازیم.")
    await update.message.reply_text(questions[0]["question"])

# -------------------------------
# گرفتن جواب‌ها
# -------------------------------
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    if user_id not in user_data:
        await update.message.reply_text("برای شروع /start رو بزن 🙂")
        return

    step = user_data[user_id]["step"]
    answers = user_data[user_id]["answers"]

    # ذخیره جواب کاربر
    key = questions[step]["key"]
    answers[key] = update.message.text

    # رفتن به مرحله بعدی
    step += 1
    if step < len(questions):
        user_data[user_id]["step"] = step
        await update.message.reply_text(questions[step]["question"])
    else:
        # پایان: نمایش روش اجرایی
        result = "✅ روش اجرایی شما تکمیل شد:\n\n"
        for q in questions:
            k = q["key"]
            result += f"🔹 {q['question']} \n👉 {answers.get(k, '-')}\n\n"

        await update.message.reply_text(result)

        # پاک کردن داده‌ها (اختیاری)
        del user_data[user_id]

# -------------------------------
# راه‌اندازی ربات
# -------------------------------
def main():
    TOKEN = "8430716754:AAH2NVjfkaGvzE1RCdM6W7ZqZve7gkTgObQ"

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("🤖 Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
