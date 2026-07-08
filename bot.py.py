import telebot
from urllib.parse import quote
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = "BOT_TOKEN"

SITE_URL = "https://radiant-croissant-097c98.netlify.app/"

bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        "Assalomu alaykum!\n\nMehmon ismini yozing.\nMasalan: Asilbek"
    )


@bot.message_handler(func=lambda message: True)
def make_link(message):
    name = message.text.strip()

    if not name:
        bot.send_message(message.chat.id, "Iltimos, ism yozing.")
        return

    encoded_name = quote(name)
    link = f"{SITE_URL}?name={encoded_name}"

    keyboard = InlineKeyboardMarkup()
    button = InlineKeyboardButton(
        "💌 Taklifnomani ochish",
        url=link
    )
    keyboard.add(button)

    with open("taklifnoma.jpg", "rb") as photo:
        bot.send_photo(
            message.chat.id,
            photo,
            caption=f"🌹 Hurmatli {name},\n\nSizni to‘yimizga taklif qilamiz.",
            reply_markup=keyboard
        )


bot.infinity_polling()
