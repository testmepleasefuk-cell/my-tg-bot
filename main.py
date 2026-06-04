import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import ChatJoinRequest

# Твой токен от BotFather
TOKEN = "7914206207:AAF4eHY70yJwhwontvi9bNJVqN58je_HPzI"

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Привязка ссылок к ID админов
MAP = {
    "https://t.me/+qtoLALplCAYwMjMy": 224328894,
    "https://t.me/+ZR4x-M5kajY1MDAy": 328410866
}

@dp.chat_join_request()
async def handle_request(event: ChatJoinRequest):
    link = event.invite_link.invite_link
    manager_id = MAP.get(link)

    if manager_id:
        # Тот самый формат сообщения
        text = f"🎉 У вас новая заявка от пользователя: {event.from_user.first_name} | id{event.from_user.id}"
        await bot.send_message(chat_id=manager_id, text=text)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())