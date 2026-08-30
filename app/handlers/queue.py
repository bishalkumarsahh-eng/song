from pyrogram import filters
from pyrogram.handlers import MessageHandler

def register(app,states):
    async def queue(_,m):
        s=await states.get(m.chat.id)
        if not s.queue:return await m.reply_text("📜 <b>Queue is empty.</b>")
        lines=[f"<b>📜 QUEUE • {len(s.queue)} tracks</b>"]
        for i,t in enumerate(s.queue[:30],1): lines.append(f"<b>{i:02}</b> · {t.title[:60]}")
        await m.reply_text("\n".join(lines))
    app.add_handler(MessageHandler(queue,filters.command("queue")))
