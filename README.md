# NovaWave VC

A fresh Telegram Voice Chat music bot architecture. The supplied reference project is **not copied into this codebase**; this project has its own modules, state model, UI, queue engine and handlers.

## Highlights
- Fast queue-first playback architecture
- Persistent player message
- Per-chat isolated sessions
- URL/search resolver through yt-dlp
- Pre-resolution of upcoming queue items
- Loop, shuffle, seek, volume state
- Admin permission layer
- MongoDB persistence
- Lyrics provider abstraction
- Playlist and library service foundations
- Health/recovery hooks

## Setup
1. Copy `.env.example` to `.env`.
2. Fill Telegram API credentials, bot token and assistant string session.
3. Set `MONGO_URI`.
4. Install dependencies and run `python -m app`.

The voice-call adapter is isolated in `app/player/voice.py`, so playback implementation can evolve without changing handlers or UI.
