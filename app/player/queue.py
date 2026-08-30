import random
from ..models import PlayerState,Track

class QueueEngine:
    def add(self,state,track): state.queue.append(track)
    def pop_next(self,state):
        if not state.queue:return None
        if state.shuffle:return state.queue.pop(random.randrange(len(state.queue)))
        return state.queue.pop(0)
    def clear(self,state): state.queue.clear()
    def remove(self,state,index):
        if 0<=index<len(state.queue):return state.queue.pop(index)
    def loop_next(self,state,finished):
        if state.loop=="track": state.queue.insert(0,finished); return finished
        if state.loop=="queue": state.queue.append(finished)
        return None
