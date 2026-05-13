import logging
from telegram import Update, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN    = "7710887586:AAE_Q3eatqbcgD6sHkvYd9s5rDkmKMU_w8o"   # cole o token novo aqui
GAME_URL = "https://weslley-bp.github.io/Coretime-Slice/"
GAME_KEY = "catch_slice"

logging.basicConfig(level=logging.INFO)

async def start(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("🍕 Play Catch the Slice", callback_game=True)]
    ])
    await update.message.reply_game(game_short_name=GAME_KEY, reply_markup=keyboard)

async def play(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("🍕 Play Catch the Slice", callback_game=True)]
    ])
    await update.message.reply_game(game_short_name=GAME_KEY, reply_markup=keyboard)

async def callback(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    if query.game_short_name == GAME_KEY:
        await query.answer(url=GAME_URL)

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("play",  play))
    app.add_handler(CallbackQueryHandler(callback))
    print("✅ Bot running...")
    app.run_polling(drop_pending_updates=True)
