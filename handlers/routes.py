from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message
from aiogram import Bot
import asyncio

router = Router()

subscribers = set()

async def notifier(bot: Bot):
    while True:
        if subscribers:
            for user_id in list(subscribers):
                try:
                    await bot.send_message(user_id, "Your standard message")
                except Exception:
                    pass

        await asyncio.sleep(10)

@router.message(Command('start'))
async def start(message: Message):
    await message.answer(
        "Hello!\n"
        "I can help with a mailing\n\n"
        "Commands:\n"
        "/subscribe - Subscribe to notifications\n"
        "/unsubscribe - Unsubscribe from notifications\n"
        "/subscribers - List of followers"
    )


@router.message(Command("subscribe"))
async def subscribe(message: Message):
    user_id = message.from_user.id

    subscribers.add(user_id)
    await message.answer("You subscribed!")

@router.message(Command("unsubscribe"))
async def unsubscribe(message: Message):
    user_id = message.from_user.id

    subscribers.discard(user_id)
    await message.answer("You are unsubscribed")

@router.message(Command("subscribers"))
async def subscribers_cmd(message: Message):
    if not subscribers:
        await message.answer("There is no subscribers")
        return

    text = 'Subscribers:\n'
    for uid in subscribers:
        text += f"{uid}\n"
    await message.answer(text)
