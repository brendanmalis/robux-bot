import math
import os
from telebot import TeleBot

TOKEN = os.getenv("8788215640:AAHDdE0Hcd2Nf1MjyxjGy7uzeM7ozPXdGVg")
bot = TeleBot(TOKEN)

robux_prices = {
    80: 0.99,
    500: 4.99,
    1000: 9.99,
    2000: 19.99,
    10000: 99.99,
    20000: 199.99
}

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "💎 Use: /rate 0.80")

@bot.message_handler(commands=['rate'])
def rate_cmd(message):
    try:
        rate = float(message.text.split()[1])

        text = f"📊 Rate: {rate}\n\n"

        for robux, usd in robux_prices.items():
            final_price = math.ceil(usd * rate * 100) / 100
            text += f"💎 {robux} Robux\n💵 ${usd} → ${final_price:.2f}\n\n"

        bot.reply_to(message, text)

    except:
        bot.reply_to(message, "❌ Use like this: /rate 0.80")

bot.infinity_polling()
