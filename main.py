import asyncio

from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import CommandStart

# Demo only.
# Production credentials are intentionally excluded.
BOT_TOKEN = "YOUR_BOT_TOKEN"


async def start_handler(message: Message) -> None:
    await message.answer(
        "Business Automation Bot\n\n"
        "This public demo shows the basic structure of a "
        "Telegram-based business automation system."
    )


async def main() -> None:
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    dp.message.register(start_handler, CommandStart())

    print("Business automation bot started.")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
