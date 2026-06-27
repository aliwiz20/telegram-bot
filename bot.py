from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "8671411309:AAH3Yc644JKvvgtoUHk0CTsotJC4MNaiueE"
CHANNEL = "@Configjjo"

users = {}

def get_link(user_id):
    return f"https://t.me/Configjjo_bot?start={user_id}"


async def is_joined(context, user_id):
    try:
        member = await context.bot.get_chat_member(CHANNEL, user_id)
        return member.status not in ["left", "kicked"]
    except:
        return False


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    user_id = user.id

    if user_id not in users:
        users[user_id] = {"refs": 0}

    # ثبت رفرال
    if context.args:
        try:
            ref = int(context.args[0])

            if ref != user_id:
                users.setdefault(ref, {"refs": 0})
                users[ref]["refs"] += 1

                # نوتیف به دعوت‌کننده
                try:
                    await context.bot.send_message(
                        chat_id=ref,
                        text=f"🎉 یه نفر با لینک دعوتت وارد ربات شد!\n👤 {user.first_name}"
                    )
                except:
                    pass

        except:
            pass

    # چک عضویت
    if not await is_joined(context, user_id):
        keyboard = [
            [InlineKeyboardButton("📢 رفتن به کانال", url="https://t.me/Configjjo")],
            [InlineKeyboardButton("✅ عضو شدم", callback_data="check")]
        ]

        await update.message.reply_text(
            "❌ برای استفاده از ربات باید در کانال عضو بشی",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )
        return

    keyboard = [
        [InlineKeyboardButton("👤 پروفایل", callback_data="profile")],
        [InlineKeyboardButton("👥 لینک دعوت", callback_data="invite")]
    ]

    await update.message.reply_text(
        "👋 به ربات خوش اومدی!",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    user_id = query.from_user.id

    if query.data == "check":
        if await is_joined(context, user_id):
            await query.message.edit_text("✅ عضویت شما تایید شد، /start رو بزن")
        else:
            await query.answer("❌ هنوز عضو کانال نشدی", show_alert=True)

    elif query.data == "profile":
        refs = users.get(user_id, {}).get("refs", 0)

        await query.message.edit_text(
            f"👤 پروفایل شما\n\n👥 تعداد زیرمجموعه: {refs}\n⭐️ امتیاز: {refs}"
        )

    elif query.data == "invite":
        link = get_link(user_id)

        await query.message.edit_text(
            f"🔗 لینک دعوت شما:\n\n{link}"
        )

    await query.answer()


app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))

print("🤖 ربات روشن شد...")
app.run_polling()