import asyncio
from ..models import PlayerState

class StateStore:
    def __init__(self):
        self._states={}; self._lock=asyncio.Lock()
    async def get(self, chat_id):
        async with self._lock:
            return self._states.setdefault(chat_id, PlayerState(chat_id))
    async def remove(self, chat_id):
        async with self._lock: self._states.pop(chat_id,None)
    async def all(self):
        async with self._lock: return list(self._states.values())
