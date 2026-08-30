from pyrogram import filters
from pyrogram.handlers import CallbackQueryHandler
from ..ui.keyboard import player
from ..ui.text import player as player_text

def register(app,manager,lyrics,db):
    async def cb(_,q):
        try:
            action,chat_id=q.data.split(":")[1:3]; chat_id=int(chat_id)
            if q.from_user and q.message and q.message.chat.id!=chat_id: return await q.answer("This player belongs to another chat.",show_alert=True)
            s=await manager.states.get(chat_id)
            if action=="pause": s=await manager.toggle_pause(chat_id)
            elif action=="next": s=await manager.next(chat_id)
            elif action=="shuffle": s.shuffle=not s.shuffle
            elif action=="loop": s.loop={"off":"track","track":"queue","queue":"off"}.get(s.loop,"off")
            elif action=="fav":
                if s.current: db.add_favorite(q.from_user.id,s.current); return await q.answer("Saved to your library ❤️")
            elif action=="lyrics":
                if not s.current:return await q.answer("Nothing is playing.",show_alert=True)
                text=await lyrics.find(s.current.title,s.current.artist)
                return await q.message.reply_text((text or "Lyrics not found.")[:4000])
            elif action=="close": return await q.message.delete()
            await q.message.edit_text(player_text(s),reply_markup=player(chat_id,s))
            await q.answer()
        except Exception as e: await q.answer(str(e)[:180],show_alert=True)
    app.add_handler(CallbackQueryHandler(cb,filters.regex(r"^pv:")))
