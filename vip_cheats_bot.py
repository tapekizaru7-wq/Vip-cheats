# vip_cheats_bot.py
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

logging.basicConfig(level=logging.INFO)

# <-- Вставь свой токен сюда (полученный у @BotFather) -->
BOT_TOKEN = "8397313497:AAHBVAEtfnL-agsLWvGW1CrJ0hqVvy__lI8"

# Категории/игры
GAMES = ["CS2", "Dota 2", "DBD", "Standoff", "Rust", "Roblox", "Valorant", "GTA 5 RP"]

# Продукты для примера — добавляй свои записи
# Формат: "Категория": [ ( "Название товара", "Короткое описание", "tg_username" ), ... ]
PRODUCTS = {
    "CS2": [
        ("NixWare", "Софт для оптимизации FPS", "vip_cheats"),
    ],
    "Dota 2": [],
    "DBD": [],
    "Standoff": [],
    "Rust": [],
    "Roblox": [],
    "Valorant": [],
    "GTA 5 RP": [],
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "👋 Вас приветствует команда *V I P | CHEATS!*\n\n"
        "Данный бот был создан для вашего удобства — ведь именно тут будут выкладываться "
        "самые новые и последние обновления на софты, программы и т.д.\n\n"
        "🎮 Приятной игры, ваш @cheatssoldout"
    )
    keyboard = [[InlineKeyboardButton("📂 Каталог", callback_data="open_catalog")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    # Отправляем сообщение с кнопкой
    await update.message.reply_text(text, parse_mode="Markdown", reply_markup=reply_markup)

async def callback_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == "open_catalog":
        keyboard = [[InlineKeyboardButton(g, callback_data=f"game:{g}")] for g in GAMES]
        keyboard.append([InlineKeyboardButton("🔙 Назад", callback_data="back_start")])
        await query.edit_message_text("Выберите игру:", reply_markup=InlineKeyboardMarkup(keyboard))

    elif data.startswith("game:"):
        game = data.split(":", 1)[1]
        items = PRODUCTS.get(game, [])
        if not items:
            await query.edit_message_text(
                text=f"❌ Пока нет товаров для {game}.",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⬅ Назад", callback_data="open_catalog")]])
            )
            return
        keyboard = []
        for i, (title, desc, tg_user) in enumerate(items):
            keyboard.append([InlineKeyboardButton(title, callback_data=f"prod:{game}:{i}")])
        keyboard.append([InlineKeyboardButton("⬅ Назад", callback_data="open_catalog")])
        await query.edit_message_text(f"Товары для {game}:", reply_markup=InlineKeyboardMarkup(keyboard))

    elif data.startswith("prod:"):
        _, game, idx = data.split(":", 2)
        idx = int(idx)
        title, desc, tg_user = PRODUCTS[game][idx]
        tg_link = f"https://t.me/{tg_user}"
        keyboard = [
            [InlineKeyboardButton("💬 Связаться с продавцом", url=tg_link)],
            [InlineKeyboardButton("⬅ Назад", callback_data=f"game:{game}")]
        ]
        text = f"*{title}*\n{desc}\n\nПродавец: @{tg_user}"
        await query.edit_message_text(text=text, parse_mode="Markdown", reply_markup=InlineKeyboardMarkup(keyboard))

    elif data == "back_start":
        keyboard = [[InlineKeyboardButton("📂 Каталог", callback_data="open_catalog")]]
        await query.edit_message_text(
            text=(
                "👋 Вас приветствует команда *V I P | CHEATS!*\n\n"
                "Данный бот был создан для вашего удобства.\n\n"
                "🎮 Приятной игры, ваш @cheatssoldout"
            ),
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(callback_handler))
    print("🤖 Бот запущен (polling)...")
    app.run_polling()

if __name__ == "__main__":
    main()
