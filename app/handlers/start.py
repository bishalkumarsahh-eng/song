from pyrogram import filters
from pyrogram.handlers import MessageHandler
from ..ui.keyboard import home
from ..ui.text import welcome

def register(app):
    async def start(_,m): await m.reply_text(welcome(m.from_user.first_name),reply_markup=home(),disable_web_page_preview=True)
    app.add_handler(MessageHandler(start,filters.command("start")))
