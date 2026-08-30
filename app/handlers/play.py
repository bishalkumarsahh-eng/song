from pyrogram import filters
from pyrogram.handlers import MessageHandler
from ..ui.keyboard import player
from ..ui.text import player as player_text

def register(app,manager,resolver):
    async def play(_,m):
        parts=m.text.split(maxsplit=1)
        q=parts[1].strip() if len(parts)>1 else ""
        if not q:
            return await m.reply_text("<b>Usage:</b> /play song name or URL")
        msg=await m.reply_text("⚡ <b>Resolving…</b>")
        try:
            track=await resolver.resolve(q,m.from_user.id,m.from_user.first_name)
            state=await manager.states.get(m.chat.id)
            if state.current:
                await manager.add(m.chat.id,track)
                await msg.edit_text(f"➕ <b>Queued</b>\n{track.title}\n\nPosition: {len(state.queue)}")
            else:
                state=await manager.start_track(m.chat.id,track)
                await msg.edit_text(player_text(state),reply_markup=player(m.chat.id,state))
        except Exception as e:
            await msg.edit_text(f"❌ <b>Playback failed</b>\n<code>{str(e)[:500]}</code>")
    app.add_handler(MessageHandler(play,filters.command(["play","vplay"])))
