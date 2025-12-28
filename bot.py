from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import CommandStart
import asyncio
from datetime import datetime

# ================= SOZLAMALAR =================

API_TOKEN = "BOT_TOKENINGNI_BU_YERGA_QO‘Y"
ADMIN_ID = 5095190579  # o‘zingning Telegram ID

bot = Bot(API_TOKEN)
dp = Dispatcher()

# har bir user buyurtmasi shu yerda saqlanadi
user_orders = {}

# ================= START =================

@dp.message(CommandStart())
async def start(message: Message):
    user_orders.pop(message.from_user.id, None)

    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🎮 PUBG UC")],
            [KeyboardButton(text="💳 Steam Wallet")]
        ],
        resize_keyboard=True
    )

    await message.answer(
        "Assalomu alaykum 👋\n\n"
        "Mahsulotni tanlang:",
        reply_markup=keyboard
    )

# ================= PUBG =================

@dp.message(F.text == "🎮 PUBG UC")
async def pubg_menu(message: Message):
    user_orders[message.from_user.id] = {"product": "PUBG UC"}

    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="60 UC — 12 000 so‘m")],
            [KeyboardButton(text="325 UC — 63 000 so‘m")],
            [KeyboardButton(text="660 UC — 126 000 so‘m")],
            [KeyboardButton(text="1800 UC — 315 000 so‘m")],
            [KeyboardButton(text="⬅️ Orqaga")]
        ],
        resize_keyboard=True
    )

    await message.answer(
        "🎮 PUBG UC paketlari:",
        reply_markup=keyboard
    )

# ================= STEAM =================

@dp.message(F.text == "💳 Steam Wallet")
async def steam_menu(message: Message):
    user_orders[message.from_user.id] = {"product": "Steam Wallet"}

    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="5 USD — 63 000 so‘m")],
            [KeyboardButton(text="10 USD — 126 000 so‘m")],
            [KeyboardButton(text="20 USD — 252 000 so‘m")],
            [KeyboardButton(text="50 USD — 630 000 so‘m")],
            [KeyboardButton(text="⬅️ Orqaga")]
        ],
        resize_keyboard=True
    )

    await message.answer(
        "💳 Steam Wallet paketlari:",
        reply_markup=keyboard
    )

# ================= PAKET TANLASH =================

@dp.message(F.text.endswith("so‘m"))
async def choose_package(message: Message):
    if message.from_user.id not in user_orders:
        await start(message)
        return

    user_orders[message.from_user.id]["package"] = message.text

    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🛒 Sotib olish")],
            [KeyboardButton(text="⬅️ Orqaga")]
        ],
        resize_keyboard=True
    )

    await message.answer(
        f"Tanlangan paket:\n{message.text}",
        reply_markup=keyboard
    )

# ================= SOTIB OLISH =================

@dp.message(F.text == "🛒 Sotib olish")
async def buy(message: Message):
    order = user_orders.get(message.from_user.id)
    if not order:
        await start(message)
        return

    await message.answer(
        "💳 To‘lov ma’lumotlari:\n"
        "Karta: 5614 ** ** 3813\n"
        "Ism: AZIZ OCHILOV\n\n"
        "To‘lovdan so‘ng CHEKNI yuboring."
    )

# ================= ORQAGA =================

@dp.message(F.text == "⬅️ Orqaga")
async def back(message: Message):
    await start(message)

# ================= CHEK =================

@dp.message(F.photo | F.document)
async def handle_check(message: Message):
    order = user_orders.get(message.from_user.id)
    if not order:
        await message.answer("❗ Avval paket tanlang.")
        return

    now = datetime.now().strftime("%d.%m.%Y %H:%M")

    caption = (
        "💰 YANGI BUYURTMA\n\n"
        f"👤 User: @{message.from_user.username}\n"
        f"🆔 ID: {message.from_user.id}\n"
        f"📦 Mahsulot: {order['product']}\n"
        f"🎯 Paket: {order['package']}\n"
        f"🕒 Vaqt: {now}"
    )

    if message.photo:
        await bot.send_photo(ADMIN_ID, message.photo[-1].
                             file_id, caption)
    else:
        await bot.send_document(ADMIN_ID, message.document.file_id, caption)

    if order["product"] == "PUBG UC":
        await message.answer("✅ Chek qabul qilindi.\nPUBG Player ID yuboring.")
    else:
        await message.answer("✅ Chek qabul qilindi.\nSteam profil linkini yuboring.")

# ================= ADMIN LIVE CHAT =================

@dp.message()
async def admin_log(message: Message):
    if message.from_user.id == ADMIN_ID:
        return

    if message.text:
        await bot.send_message(
            ADMIN_ID,
            f"📩 CLIENT YOZDI\n"
            f"👤 @{message.from_user.username}\n"
            f"🆔 {message.from_user.id}\n\n"
            f"{message.text}"
        )

# ================= RUN =================

async def main():
    await dp.start_polling(bot)

if name == "__main__":
    asyncio.run(main())