import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

def flag(name, default=False):
    return os.getenv(name, str(default)).lower() in {"1","true","yes","on"}

@dataclass(frozen=True)
class Settings:
    api_id: int = int(os.getenv("API_ID", "0"))
    api_hash: str = os.getenv("API_HASH", "")
    bot_token: str = os.getenv("BOT_TOKEN", "")
    assistant_session: str = os.getenv("ASSISTANT_SESSION", "")
    mongo_uri: str = os.getenv("MONGO_URI", "")
    owner_id: int = int(os.getenv("OWNER_ID", "0"))
    log_chat_id: int = int(os.getenv("LOG_CHAT_ID", "0") or 0)
    duration_limit: int = int(os.getenv("DURATION_LIMIT", "360"))
    queue_limit: int = int(os.getenv("QUEUE_LIMIT", "100"))
    auto_leave: bool = flag("AUTO_LEAVE", True)

    def validate(self):
        required = {"API_ID":self.api_id,"API_HASH":self.api_hash,"BOT_TOKEN":self.bot_token,"ASSISTANT_SESSION":self.assistant_session}
        missing=[k for k,v in required.items() if not v]
        if missing: raise RuntimeError("Missing environment variables: " + ", ".join(missing))

settings=Settings()
