import aiohttp

class Lyrics:
    async def find(self, title, artist=""):
        q=f"{title} {artist}".strip()
        try:
            async with aiohttp.ClientSession() as s:
                async with s.get("https://lrclib.net/api/search",params={"q":q},timeout=10) as r:
                    if r.status!=200:return None
                    data=await r.json()
            if not data:return None
            return data[0].get("syncedLyrics") or data[0].get("plainLyrics")
        except Exception:return None
