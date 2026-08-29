from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

router = Router()


@router.message(CommandStart())
async def start_handler(message: Message) -> None:
    await message.answer(
        "Welcome to the Business Automation Demo.\n\n"
        "Available features include order tracking, "
        "workflow management, reporting, and admin tools."
    )
