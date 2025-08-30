import os
import telebot
from flask import Flask, request

# --- Bot Setup ---
BOT_TOKEN = os.getenv("BOT_TOKEN", "8086950035:AAHiifSvt-pxTNJi5N76ZkaXKpZNSIAP2P0")
bot = telebot.TeleBot(BOT_TOKEN)

# --- Flask App ---
app = Flask(__name__)

# --- Bot Commands ---
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "👋 Welcome! Send /me to get your details.")

@bot.message_handler(commands=['me'])
def send_me(message):
    user = message.from_user
    user_id = user.id
    first_name = user.first_name or ""
    last_name = user.last_name or ""
    username = f"@{user.username}" if user.username else "❌ No username"
    profile_link = f"<a href='tg://user?id={user_id}'>Open Chat</a>"

    text = (
        f"🆔 ID: <code>{user_id}</code>\n"
        f"👤 Name: {first_name} {last_name}\n"
        f"🔗 Username: {username}\n"
        f"📩 Profile Link: {profile_link}"
    )
    bot.send_message(message.chat.id, text, parse_mode="HTML")

# --- Webhook Route ---
@app.route(f"/{BOT_TOKEN}", methods=["POST"])
def webhook():
    json_update = request.get_data().decode("utf-8")
    update = telebot.types.Update.de_json(json_update)
    bot.process_new_updates([update])
    return "OK", 200

@app.route("/", methods=["GET"])
def home():
    return "Bot is running with webhook!", 200

# --- For local debugging (not needed on Vercel) ---
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)))