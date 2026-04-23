import asyncio
import os
import sys
import logging
from pathlib import Path
import django
from dotenv import load_dotenv

load_dotenv()

# basic logging so we can see incoming messages and handler activity
logging.basicConfig(level=logging.INFO)

# Ensure project root is on sys.path so sibling packages like `config` can be imported
# when this file is executed directly (python bot/main.py).
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import CommandStart, Command

# keyboard
from bot.keyboards.main_menu import main_menu

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    logging.error("BOT_TOKEN environment variable is not set. The bot cannot start without a token.")
    sys.exit(1)

bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start_handler(message: Message):
    await message.answer(
        "Привет! Добро пожаловать в Coffee Bot ☕\n\n"
        "Напиши /menu чтобы посмотреть меню."
    )


@dp.message(Command(commands=["menu"]))
async def menu_handler(message: Message):
    """Send the main menu keyboard when user sends /menu."""
    await message.answer("Выберите действие:", reply_markup=main_menu)


# Fallback: catch any message that starts with '/' (a command) to confirm updates arrive and help debugging
@dp.message(lambda message: bool(getattr(message, 'text', None) and message.text.startswith('/')))
async def any_command_handler(message: Message):
    logging.info('Received command: %s from chat id=%s', message.text, getattr(message.chat, 'id', None))
    # reply so user in Telegram sees confirmation
    await message.answer(f"Команда получена: {message.text}")


async def main():
    try:
        me = await bot.get_me()
        logging.info(f"Bot started: @{me.username} (id={me.id})")
    except Exception as e:
        logging.exception('Failed to contact Telegram API (check BOT_TOKEN and network)')
        raise

    logging.info('Starting polling...')
    try:
        await dp.start_polling(bot, skip_updates=True)
    except Exception:
        logging.exception('Polling stopped with exception')
        raise


if __name__ == "__main__":
    asyncio.run(main())