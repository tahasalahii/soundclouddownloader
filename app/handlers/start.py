from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    await message.answer(
        "Hi there! 👋\n"
        "Send me a SoundCloud track link, and I'll show you the available audio qualities to download."
    )
