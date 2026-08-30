from pyrogram.types import InlineKeyboardButton, InlineKeyboardMarkup

def player(chat_id, state):
    return InlineKeyboardMarkup([
      [InlineKeyboardButton("⏮",callback_data=f"pv:replay:{chat_id}"),InlineKeyboardButton("⏪ 10s",callback_data=f"pv:seekm:{chat_id}"),InlineKeyboardButton("▶️" if state.paused else "⏸",callback_data=f"pv:pause:{chat_id}"),InlineKeyboardButton("10s ⏩",callback_data=f"pv:seekp:{chat_id}"),InlineKeyboardButton("⏭",callback_data=f"pv:next:{chat_id}")],
      [InlineKeyboardButton("🔀" if not state.shuffle else "🔀 ON",callback_data=f"pv:shuffle:{chat_id}"),InlineKeyboardButton(f"🔁 {state.loop.upper()}",callback_data=f"pv:loop:{chat_id}"),InlineKeyboardButton("❤️",callback_data=f"pv:fav:{chat_id}"),InlineKeyboardButton("📜 Queue",callback_data=f"pv:queue:{chat_id}")],
      [InlineKeyboardButton("🎤 Lyrics",callback_data=f"pv:lyrics:{chat_id}"),InlineKeyboardButton("🎚 Audio",callback_data=f"pv:audio:{chat_id}"),InlineKeyboardButton("📡 VC",callback_data=f"pv:vc:{chat_id}")],
      [InlineKeyboardButton("⚙ Settings",callback_data=f"pv:settings:{chat_id}"),InlineKeyboardButton("✕ Close",callback_data=f"pv:close:{chat_id}")]
    ])

def home():
    return InlineKeyboardMarkup([[InlineKeyboardButton("🎧 Player",callback_data="home:player"),InlineKeyboardButton("🔎 Search",callback_data="home:search")],[InlineKeyboardButton("📜 Queue",callback_data="home:queue"),InlineKeyboardButton("❤️ Library",callback_data="home:library")],[InlineKeyboardButton("🎤 Lyrics",callback_data="home:lyrics"),InlineKeyboardButton("⚙ Settings",callback_data="home:settings")],[InlineKeyboardButton("➕ Add to Group",callback_data="home:add")]])
