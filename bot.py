import os
import re
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

BOT_TOKEN = os.environ.get('BOT_TOKEN')  # We’ll set this in Railway
TOPIC_ID = 628  # We'll get the topic ID later

arabic = re.compile(r'[\u0600-\u06FF]')

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message
    if not msg or not msg.is_topic_message:
        return
    print(msg.message_thread_id)  # debug line to get topic ID
    if msg.message_thread_id != TOPIC_ID:
        return
    text = msg.text or ""
    if arabic.search(text):
        await msg.delete()
        print(f"Deleted message: {text}")

app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT, handle))
print("Bot is running... ✅")
app.run_polling()
