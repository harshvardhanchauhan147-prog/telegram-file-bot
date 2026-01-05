from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
from telegram.error import BadRequest
import json, os

# ----------------- BOT DETAILS -----------------
BOT_TOKEN = "8112061793:AAEYm6wNhftHUEaxwmHBpVq6WvCtocGZzHY"
OWNER_ID = 7296670125   # Tumhari Telegram ID

CHANNELS = [
    "@Files_update",
    "@VERDiCT_7x"
]

DB_FILE = "files.json"

# ----------------- DATABASE FUNCTIONS -----------------
def load_db():
    if not os.path.exists(DB_FILE):
        return {}
    with open(DB_FILE, "r") as f:
        return json.load(f)


def save_db(data):
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=2)

# ----------------- FORCE JOIN CHECK -----------------
async def is_joined(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    async def is_joined(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    try:
        # Pehla channel check
        member1 = await context.bot.get_chat_member(1003314238847, user_id)
        if member1.status in ["left", "kicked"]:
            return False

        # Dusra channel check
        member2 = await context.bot.get_chat_member(1003569073647, user_id)
        if member2.status in ["left", "kicked"]:
            return False

    except:
        return False

    return True
