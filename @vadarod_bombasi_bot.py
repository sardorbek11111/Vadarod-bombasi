import asyncio,os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from buttons import boom
load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")

dp = Dispatcher()


# Command handler
@dp.message(Command("start"))
async def command_start_handler(message: Message) -> None:
    await message.answer("salom",reply_markup=boom)

@dp.callback_query()
async def callback_query_handler(callback: CallbackQuery) -> None:
    if callback.data == "AWM":

        await callback.answer("")
        await callback.message.answer("Kalbasa yeb bo'kib o'l")
    elif callback.data == "M416,M16,M24":
        await callback.answer()
        await callback.message.answer("Saiska yeb bo'kib o'l")
    elif callback.data == "DSR":
        await callback.answer("")
        await callback.message.answer("Pichini yeb bo'kib o'l")
    elif callback.data == "AWP":
        await callback.answer("")
        await callback.message.answer("Banan yeb bo'kib o'l")
    elif callback.data == "Kar98K":
        await callback.answer("")
        await callback.message.answer("Mol go'shti yeb bo'kib o'l")
    elif callback.data == "AMR":
        await callback.answer("")
        await callback.message.answer("Qo'y go'shti yeb bo'kib o'l")
    elif callback.data == "Groza":
        await callback.answer("")
        await callback.message.answer("Roltn yeb bo'kib o'l")
    elif callback.data == "AUG":
        await callback.answer("")
        await callback.message.answer("Tuxum yeb bo'kib o'l")
    elif callback.data == "QBZ":
        await callback.answer("")
        await callback.message.answer("Osh yeb bo'kib o'l")


# Run the bot
async def main() -> None:
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
