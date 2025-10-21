import telebot
import openai
import os

# Telegram bot token (BotFather'dan olingan)
TELEGRAM_BOT_TOKEN = "BU_YERGA_SENING_BOT_TOKENINGNI_KIRIT"

# OpenAI API key (platform.openai.com/account/api-keys dan)
OPENAI_API_KEY = "BU_YERGA_OPENAI_API_KEYINGNI_KIRIT"

bot = telebot.TeleBot(TELEGRAM_BOT_TOKEN)
openai.api_key = OPENAI_API_KEY

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Salom! 🎵 Men AI asosidagi musiqa va so'zlar botiman. Menga savol yoki so'z yubor!")

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "Sen foydalanuvchiga musiqa, so'z yoki javob bilan yordam beruvchi Telegram botsan."},
            {"role": "user", "content": message.text},
        ]
    )
    bot.reply_to(message, response.choices[0].message["content"])

print("Bot ishga tushdi...")
bot.polling()
