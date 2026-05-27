import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
import random

BOT_TOKEN = "8621739796:AAGUdhJUhJfyVerSiSajua3dcRuA6S7LHnY"

bot = telebot.TeleBot(BOT_TOKEN)

OWNER_ID = 2092116930

user_data = {}

teams = [
    "CSK 🟡",
    "MI 🔵",
    "RCB 🔥",
    "KKR 💜",
    "RR 🩷",
    "SRH 🧡",
    "DC ❤️",
    "GT 🩵",
    "LSG 💚",
    "PBKS ❤️"
]

sizes = ["S", "M", "L", "XL", "XXL"]

@bot.message_handler(commands=['start'])
def start(message):

    markup = ReplyKeyboardMarkup(resize_keyboard=True)

    for team in teams:
        markup.add(KeyboardButton(team))

    bot.send_message(
        message.chat.id,
        """
🔥 Welcome To IPL Jersey Hub

Match-day drip starts here 👀🏏

✨ Premium Jerseys
🚚 Fast Shipping
💯 Trusted Store

Pick your jersey below 👇
        """,
        reply_markup=markup
    )

@bot.message_handler(func=lambda m: m.text in teams)
def select_team(message):

    user_data[message.chat.id] = {
        "team": message.text
    }

    markup = ReplyKeyboardMarkup(resize_keyboard=True)

    for size in sizes:
        markup.add(KeyboardButton(size))

    bot.send_message(
        message.chat.id,
        f"""
W choice 👕🔥

Selected Jersey:
{message.text}

Now choose your size carefully 👇
        """,
        reply_markup=markup
    )

@bot.message_handler(func=lambda m: m.text in sizes)
def select_size(message):

    user_data[message.chat.id]["size"] = message.text

    bot.send_message(
        message.chat.id,
        """
📍 Drop your full delivery address below.

Make sure it’s correct to avoid delivery issues 👀
        """
    )

    bot.register_next_step_handler(message, get_address)

def get_address(message):

    user_data[message.chat.id]["address"] = message.text

    markup = ReplyKeyboardMarkup(resize_keyboard=True)

    markup.add("Online Payment 💳")
    markup.add("COD 🚚")

    bot.send_message(
        message.chat.id,
        """
Almost done fam 😮‍💨🔥

Choose your payment method below 👇
        """,
        reply_markup=markup
    )

@bot.message_handler(func=lambda m: m.text == "COD 🚚")
def cod(message):

    bot.send_message(
        message.chat.id,
        """
🚚 COD is currently unavailable.

We’ll enable it soon 👀
Please use Online Payment for now 💳
        """
    )

@bot.message_handler(func=lambda m: m.text == "Online Payment 💳")
def online_payment(message):

    markup = ReplyKeyboardMarkup(resize_keyboard=True)

    markup.add("rubyvardan@fam")
    markup.add("hemasolapure@axl")

    bot.send_message(
        message.chat.id,
        """
💳 Choose the UPI ID for payment below 👇

After payment click the same option you paid to.
        """,
        reply_markup=markup
    )

@bot.message_handler(func=lambda m: m.text in ["rubyvardan@fam", "hemasolapure@axl"])
def payment_selected(message):

    user_data[message.chat.id]["upi"] = message.text

    bot.send_message(
        message.chat.id,
        f"""
✅ UPI Selected:
{message.text}

Send payment & then upload screenshot below 📸

Our team will verify it quickly ⚡
        """
    )

@bot.message_handler(content_types=['photo'])
def photo_handler(message):

    order_id = random.randint(10000, 99999)

    caption = f"""
🔥 NEW ORDER REQUEST

🆔 Order ID: {order_id}

👤 Username: @{message.from_user.username}

🏏 Jersey: {user_data[message.chat.id]['team']}

📏 Size: {user_data[message.chat.id]['size']}

📍 Address:
{user_data[message.chat.id]['address']}

💳 UPI:
{user_data[message.chat.id]['upi']}
    """

    markup = InlineKeyboardMarkup()

    approve = InlineKeyboardButton(
        "✅ Approve",
        callback_data=f"approve_{message.chat.id}"
    )

    reject = InlineKeyboardButton(
        "❌ Reject",
        callback_data=f"reject_{message.chat.id}"
    )

    markup.add(approve, reject)

    bot.send_photo(
        OWNER_ID,
        message.photo[-1].file_id,
        caption=caption,
        reply_markup=markup
    )

    bot.send_message(
        message.chat.id,
        """
⏳ Payment submitted successfully.

Verification usually takes under 30 mins 👀

Please wait while our team checks your payment 🔥
        """
    )

@bot.callback_query_handler(func=lambda call: True)
def callback(call):

    if call.data.startswith("approve_"):

        user_id = int(call.data.split("_")[1])

        bot.send_message(
            user_id,
            """
✅ ORDER CONFIRMED 🔥

Your jersey order has been placed successfully 🏏

Thanks for shopping with us 💫

Need help?
DM us on Instagram 👇

https://www.instagram.com/ipl.jerseyy
            """
        )

        bot.answer_callback_query(call.id, "Order Approved")

    elif call.data.startswith("reject_"):

        user_id = int(call.data.split("_")[1])

        bot.send_message(
            user_id,
            """
❌ Payment verification failed.

If you think this is a mistake,
please contact support on Instagram 👇

https://www.instagram.com/ipl.jerseyy
            """
        )

        bot.answer_callback_query(call.id, "Order Rejected")

print("🔥 Bot Running...")

bot.infinity_polling()