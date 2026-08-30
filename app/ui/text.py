def welcome(name):
    return (f"<b>ＮＯＶＡＷＡＶＥ</b>\n\n"
            f"Hey {name}, your Voice Chat music cockpit is ready.\n\n"
            "⚡ Fast queue resolution\n🎧 Clean VC playback\n🎛 Persistent controls\n"
            "📜 Smart queue\n❤️ Personal library\n🎤 Lyrics\n\n"
            "<i>Use /play to start a session.</i>")

def player(state):
    if not state.current:
        return "<b>🎧 PLAYER</b>\n\nNo track is playing."
    t=state.current
    return (f"<b>🎧 NOW PLAYING</b>\n\n<b>{t.title}</b>\n{t.artist}\n\n"
            f"<b>Queue:</b> {len(state.queue)}  •  <b>Loop:</b> {state.loop.upper()}  •  <b>Volume:</b> {state.volume}%")
