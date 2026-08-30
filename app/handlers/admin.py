from pyrogram import filters
from pyrogram.handlers import MessageHandler
from pyrogram.enums import ChatMemberStatus

def register(app,manager,settings):
    async def clear(_,m):
        member=await app.get_chat_member(m.chat.id,m.from_user.id)
        if member.status not in {ChatMemberStatus.OWNER,ChatMemberStatus.ADMINISTRATOR} and m.from_user.id!=settings.owner_id:return
        s=await manager.states.get(m.chat.id); s.queue.clear(); await m.reply_text("🧹 <b>Queue cleared.</b>")
    app.add_handler(MessageHandler(clear,filters.command("clear")))
