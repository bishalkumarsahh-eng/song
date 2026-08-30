import asyncio,time
from .queue import QueueEngine
from ..ui.text import player as player_text

class PlayerManager:
    def __init__(self,states,resolver,voice,db,limit=100):
        self.states=states; self.resolver=resolver; self.voice=voice; self.db=db; self.queue=QueueEngine(); self.limit=limit; self.locks={}
    def lock(self,c): return self.locks.setdefault(c,asyncio.Lock())
    async def add(self,chat_id,track):
        state=await self.states.get(chat_id)
        if len(state.queue)>=self.limit: raise ValueError("Queue limit reached.")
        self.queue.add(state,track); return state
    async def start_track(self,chat_id,track):
        async with self.lock(chat_id):
            state=await self.states.get(chat_id)
            track=await self.resolver.stream(track)
            state.current=track; state.paused=False; state.position=0; state.started_at=time.monotonic()
            await self.voice.join(chat_id,track.stream_url)
            self.db.save_history(chat_id,track,track.requested_by)
            asyncio.create_task(self._prefetch(chat_id,state))
            return state
    async def next(self,chat_id):
        async with self.lock(chat_id):
            state=await self.states.get(chat_id); old=state.current
            repeated=self.queue.loop_next(state,old) if old else None
            track=repeated or self.queue.pop_next(state)
            if not track: state.current=None; return state
            track=await self.resolver.stream(track); state.current=track; state.paused=False; state.position=0; state.started_at=time.monotonic()
            await self.voice.change(chat_id,track.stream_url); asyncio.create_task(self._prefetch(chat_id,state)); return state
    async def _prefetch(self,chat_id,state):
        # Resolve upcoming tracks without mutating the visible queue.
        for track in state.queue[:3]:
            if not track.stream_url:
                try: await self.resolver.stream(track)
                except Exception: pass
    async def toggle_pause(self,c):
        s=await self.states.get(c)
        if s.paused: await self.voice.resume(c)
        else: await self.voice.pause(c)
        s.paused=not s.paused; return s
    async def stop(self,c):
        await self.voice.stop(c); s=await self.states.get(c); s.current=None; s.queue.clear(); return s
