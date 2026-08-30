class LibraryService:
    def __init__(self, db): self.db=db
    def add(self,user_id,track): self.db.add_favorite(user_id,track)
    def list(self,user_id): return self.db.favorites(user_id)
