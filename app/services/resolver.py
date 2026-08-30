import asyncio
from yt_dlp import YoutubeDL
from ..models import Track

class Resolver:
    def __init__(self, duration_limit=360):
        self.duration_limit=duration_limit
    async def search(self, query, limit=6):
        return await asyncio.to_thread(self._search, query, limit)
    def _search(self,q,limit):
        opts={"quiet":True,"skip_download":True,"extract_flat":"in_playlist","noplaylist":True}
        with YoutubeDL(opts) as ydl:
            data=ydl.extract_info(f"ytsearch{limit}:{q}",download=False)
        return [self._track(x) for x in data.get("entries",[]) if x]
    async def resolve(self, value, requester_id=0, requester_name="Unknown"):
        return await asyncio.to_thread(self._resolve,value,requester_id,requester_name)
    def _resolve(self,value,uid,name):
        opts={"quiet":True,"skip_download":True,"noplaylist":True,"format":"bestaudio/best"}
        with YoutubeDL(opts) as ydl:
            data=ydl.extract_info(value,download=False)
        if data.get("entries"): data=data["entries"][0]
        duration=int(data.get("duration") or 0)
        if duration and duration>self.duration_limit: raise ValueError("Track exceeds the configured duration limit.")
        return self._track(data,uid,name)
    def _track(self,x,uid=0,name="Unknown"):
        return Track(title=x.get("title") or "Unknown",url=x.get("webpage_url") or x.get("original_url") or x.get("url"),duration=int(x.get("duration") or 0),artist=x.get("uploader") or "Unknown",thumbnail=x.get("thumbnail"),requested_by=uid,requester_name=name,id=x.get("id") or "")
    async def stream(self,track):
        return await asyncio.to_thread(self._stream,track)
    def _stream(self,track):
        opts={"quiet":True,"skip_download":True,"format":"bestaudio/best","noplaylist":True}
        with YoutubeDL(opts) as ydl:
            info=ydl.extract_info(track.url,download=False)
        track.stream_url=info.get("url")
        return track
