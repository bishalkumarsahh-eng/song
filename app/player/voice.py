import asyncio
from typing import Optional

try:
    from pytgcalls import PyTgCalls
    from pytgcalls.types import MediaStream
except Exception:
    PyTgCalls=None; MediaStream=None

class VoiceEngine:
    """Only module that knows the concrete VC library. Handlers never call it directly."""
    def __init__(self, assistant):
        self.assistant=assistant; self.call=None
    async def start(self):
        if PyTgCalls is None: raise RuntimeError("py-tgcalls is not installed")
        self.call=PyTgCalls(self.assistant)
        await self.call.start()
    async def join(self,chat_id,stream_url):
        if not self.call: raise RuntimeError("Voice engine is not started")
        # py-tgcalls API is isolated here intentionally.
        await self.call.play(chat_id, MediaStream(stream_url))
    async def change(self,chat_id,stream_url):
        await self.call.change_stream(chat_id, MediaStream(stream_url))
    async def pause(self,chat_id): await self.call.pause(chat_id)
    async def resume(self,chat_id): await self.call.resume(chat_id)
    async def leave(self,chat_id): await self.call.leave_call(chat_id)
    async def stop(self,chat_id): await self.leave(chat_id)
