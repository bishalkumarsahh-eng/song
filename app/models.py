from dataclasses import dataclass, field
from typing import Optional

@dataclass
class Track:
    title: str
    url: str
    stream_url: Optional[str]=None
    duration: int=0
    artist: str="Unknown"
    thumbnail: Optional[str]=None
    requested_by: int=0
    requester_name: str="Unknown"
    source: str="youtube"
    id: str=""

@dataclass
class PlayerState:
    chat_id: int
    current: Optional[Track]=None
    queue: list[Track]=field(default_factory=list)
    paused: bool=False
    volume: int=100
    loop: str="off"
    shuffle: bool=False
    panel_chat_id: Optional[int]=None
    panel_message_id: Optional[int]=None
    position: float=0.0
    started_at: float=0.0
    locked: bool=False
