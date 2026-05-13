from telegram import (
    Update,
    ReplyKeyboardMarkup,
    KeyboardButton
)

from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = "8612822817:AAGqKBYNgC-3qfxct0JnDRh-XCoKHuFrYWE"


# ================= LANGUAGES =================
LANGUAGES = {
    "🇺🇿 O'zbekcha": "uz",
    "🇹🇯 Тоҷикча": "tj",
    "🇷🇺 Русский": "ru",
    "🇬🇧 English": "en"
}


TEXTS = {

    "uz": {
        "welcome": "👋 Xush kelibsiz!\nTilni tanlang:",
        "menu": "🏠 Asosiy menyu",
        "furniture": "🪑 Mebellar",
        "order": "🛒 Mebel buyurtma",
        "repair": "🔧 Ta'mirlash",
        "contact": "📞 Bog'lanish",
        "location": "📍 Lokatsiya",
        "back": "⬅️ Orqaga",
        "send_phone": "📞 Telefon raqam yuborish",
        "send_location": "📍 Lokatsiyani yuborish"
    },

    "tj": {
        "welcome": "👋 Хуш омадед!\nЗабонро интихоб кунед:",
        "menu": "🏠 Менюи асосӣ",
        "furniture": "🪑 Мебелҳо",
        "order": "🛒 Фармоиши мебел",
        "repair": "🔧 Таъмир",
        "contact": "📞 Тамос",
        "location": "📍 Локатсия",
        "back": "⬅️ Бозгашт",
        "send_phone": "📞 Ирсоли рақам",
        "send_location": "📍 Ирсоли локация"
    },

    "ru": {
        "welcome": "👋 Добро пожаловать!\nВыберите язык:",
        "menu": "🏠 Главное меню",
        "furniture": "🪑 Мебель",
        "order": "🛒 Заказать мебель",
        "repair": "🔧 Ремонт",
        "contact": "📞 Контакты",
        "location": "📍 Локация",
        "back": "⬅️ Назад",
        "send_phone": "📞 Отправить номер",
        "send_location": "📍 Отправить локацию"
    },

    "en": {
        "welcome": "👋 Welcome!\nChoose language:",
        "menu": "🏠 Main menu",
        "furniture": "🪑 Furniture",
        "order": "🛒 Order furniture",
        "repair": "🔧 Repair",
        "contact": "📞 Contact",
        "location": "📍 Location",
        "back": "⬅️ Back",
        "send_phone": "📞 Send phone number",
        "send_location": "📍 Send location"
    }
}


# ================= MAIN MENU =================
def main_menu(lang):

    t = TEXTS[lang]

    keyboard = [
        [t["furniture"], t["order"]],
        [t["repair"], t["contact"]],
        [t["location"]]
    ]

    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)


# ================= FURNITURE MENU =================
def furniture_menu(lang):

    t = TEXTS[lang]

    keyboard = [
        ["Stol", "Stul"],
        ["Shkaf", "Divan"],
        [t["back"]]
    ]

    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)


# ================= START =================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    keyboard = [
        ["🇺🇿 O'zbekcha"],
        ["🇹🇯 Тоҷикча"],
        ["🇷🇺 Русский"],
        ["🇬🇧 English"]
    ]

    await update.message.reply_text(
        "🌍 Tilni tanlang / Choose language",
        reply_markup=ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    )


# ================= CONTACT =================
async def ask_phone(update: Update, context: ContextTypes.DEFAULT_TYPE):

    lang = context.user_data.get("lang", "uz")
    t = TEXTS[lang]

    keyboard = [
        [KeyboardButton(t["send_phone"], request_contact=True)],
        [t["back"]]
    ]

    await update.message.reply_text(
        "📞 Telefon raqamingizni yuboring:",
        reply_markup=ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    )


async def handle_contact(update: Update, context: ContextTypes.DEFAULT_TYPE):

    phone = update.message.contact.phone_number

    await update.message.reply_text(
        f"📞 Raqam qabul qilindi: {phone}\n"
        f"✅ Tez orada bog‘lanamiz."
    )


# ================= LOCATION =================
async def ask_location(update: Update, context: ContextTypes.DEFAULT_TYPE):

    lang = context.user_data.get("lang", "uz")
    t = TEXTS[lang]

    keyboard = [
        [KeyboardButton(t["send_location"], request_location=True)],
        [t["back"]]
    ]

    await update.message.reply_text(
        "📍 Lokatsiyani yuboring:",
        reply_markup=ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    )


async def handle_location(update: Update, context: ContextTypes.DEFAULT_TYPE):

    loc = update.message.location

    await update.message.reply_text(
        f"📍 Lokatsiya qabul qilindi!\n"
        f"Latitude: {loc.latitude}\n"
        f"Longitude: {loc.longitude}"
    )


# ================= FURNITURE INFO =================
async def furniture_info(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = update.message.text

    data = {

        "Stol":
        "🪵 Stol\n"
        "💰 Narx: 500,000 so'm\n"
        "⭐ Premium sifat",

        "Stul":
        "🪑 Stul\n"
        "💰 Narx: 150,000 so'm\n"
        "⭐ Kuchli material",

        "Shkaf":
        "🚪 Shkaf\n"
        "💰 Buyurtma asosida\n"
        "⭐ Zamonaviy dizayn",

        "Divan":
        "🛋 Divan\n"
        "💰 Narx: 2,000,000 so'm\n"
        "⭐ Komfort premium"
    }

    if text in data:
        await update.message.reply_text(data[text])


# ================= ORDER =================
async def order_mode(update: Update, context: ContextTypes.DEFAULT_TYPE):

    context.user_data["order"] = True

    await update.message.reply_text(
        "🛒 Qanday mebel kerak?"
    )


async def handle_order(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = update.message.text.lower()

    if "stol" in text:
        msg = "🪵 Stol buyurtma qilindi!"
    elif "stul" in text:
        msg = "🪑 Stul buyurtma qilindi!"
    elif "shkaf" in text:
        msg = "🚪 Shkaf buyurtma qilindi!"
    elif "divan" in text:
        msg = "🛋 Divan buyurtma qilindi!"
    else:
        msg = "✅ Buyurtma qabul qilindi!"

    await update.message.reply_text(
        msg + "\n📞 Tez orada bog‘lanamiz."
    )

    context.user_data["order"] = False


# ================= REPAIR =================
async def repair_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):

    context.user_data["repair"] = True

    await update.message.reply_text(
        "🔧 Ta'mirlash xizmati\n\n"
        "🪑 Stul\n"
        "🛋 Divan\n"
        "🚪 Shkaf\n"
        "🪵 Stol\n\n"
        "📞 Raqamingizni yuboring."
    )


async def handle_repair(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
        "🔧 Ta'mirlash so‘rovi qabul qilindi!"
    )

    context.user_data["repair"] = False


# ================= MESSAGE HANDLER =================
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = update.message.text

    # CONTACT
    if update.message.contact:
        await handle_contact(update, context)
        return

    # LOCATION
    if update.message.location:
        await handle_location(update, context)
        return

    # LANGUAGE
    if text in LANGUAGES:

        lang = LANGUAGES[text]
        context.user_data["lang"] = lang

        await update.message.reply_text(
            TEXTS[lang]["menu"],
            reply_markup=main_menu(lang)
        )

        return

    lang = context.user_data.get("lang", "uz")
    t = TEXTS[lang]

    # MENU
    if text == t["furniture"]:

        await update.message.reply_text(
            t["furniture"],
            reply_markup=furniture_menu(lang)
        )

    elif text == t["contact"]:
        await ask_phone(update, context)

    elif text == t["location"]:
        await ask_location(update, context)

    elif text == t["order"]:
        await order_mode(update, context)

    elif text == t["repair"]:
        await repair_menu(update, context)

    elif text == t["back"]:
        await update.message.reply_text(
            t["menu"],
            reply_markup=main_menu(lang)
        )

    # FURNITURES
    elif text in ["Stol", "Stul", "Shkaf", "Divan"]:
        await furniture_info(update, context)

    # ORDER
    elif context.user_data.get("order"):
        await handle_order(update, context)

    # REPAIR
    elif context.user_data.get("repair"):
        await handle_repair(update, context)

    else:
        await update.message.reply_text(
            "⚠️ Iltimos menyudan foydalaning."
        )


# ================= RUN BOT =================
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.ALL, handle_message))

print("🤖 Bot ishlayapti...")
app.run_polling()
