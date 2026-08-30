from datetime import datetime, timezone
from pymongo import MongoClient

class MongoStore:
    def __init__(self, uri):
        self.enabled=bool(uri); self.client=MongoClient(uri) if uri else None
        self.db=self.client["novawave"] if self.client else None
    def save_history(self, chat_id, track, user_id):
        if not self.enabled: return
        self.db.history.insert_one({"chat_id":chat_id,"user_id":user_id,"title":track.title,"url":track.url,"ts":datetime.now(timezone.utc)})
    def favorites(self, user_id):
        if not self.enabled: return []
        return list(self.db.favorites.find({"user_id":user_id}).sort("ts",-1).limit(100))
    def add_favorite(self,user_id,track):
        if not self.enabled:return
        self.db.favorites.update_one({"user_id":user_id,"url":track.url},{"$set":{"title":track.title,"url":track.url,"ts":datetime.now(timezone.utc)}},upsert=True)
