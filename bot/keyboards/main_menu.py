from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="💰 Продажа"), KeyboardButton(text="🧾 Расходы")],
        [KeyboardButton(text="📊 Отчеты"), KeyboardButton(text="💰 Баланс")],
        [KeyboardButton(text="🟢 Открыть смену")],
        [KeyboardButton(text="👤 Переключить бариста")],
        [KeyboardButton(text="👥 Пользователи"), KeyboardButton(text="ℹ️ Помощь")],
    ],
    resize_keyboard=True
)