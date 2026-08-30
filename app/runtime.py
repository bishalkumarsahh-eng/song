from pyrogram import Client
from .config import settings
from .storage.memory import StateStore
from .storage.mongo import MongoStore
from .services.resolver import Resolver
from .services.lyrics import Lyrics
from .services.library import LibraryService
from .player.voice import VoiceEngine
from .player.manager import PlayerManager
from .handlers import start,play,callbacks,queue,admin

class NovaWave:
    def __init__(self):
        settings.validate()
        self.bot=Client("novawave_bot",api_id=settings.api_id,api_hash=settings.api_hash,bot_token=settings.bot_token,workers=32)
        self.assistant=Client("novawave_assistant",api_id=settings.api_id,api_hash=settings.api_hash,session_string=settings.assistant_session)
        self.states=StateStore(); self.db=MongoStore(settings.mongo_uri); self.resolver=Resolver(settings.duration_limit); self.lyrics=Lyrics(); self.voice=VoiceEngine(self.assistant)
        self.manager=PlayerManager(self.states,self.resolver,self.voice,self.db,settings.queue_limit)
    async def start(self):
        await self.assistant.start(); await self.voice.start(); await self.bot.start()
        start.register(self.bot); play.register(self.bot,self.manager,self.resolver); callbacks.register(self.bot,self.manager,self.lyrics,self.db); queue.register(self.bot,self.states); admin.register(self.bot,self.manager,settings)
        print("NovaWave VC is online")
    async def idle(self):
        from pyrogram import idle
        await idle()
