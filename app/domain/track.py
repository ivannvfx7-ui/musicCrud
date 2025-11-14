from dataclasses import dataclass
from typing import Optional
from datetime import datetime


@dataclass
class Track:
    id: Optional[str]
    title: str
    artist: str
    album: Optional[str] = None
    duration: Optional[int] = None
    genre: Optional[str] = None
    created_at: Optional[str] = None
    updated_at: Optional[str] = None


class TrackRepository:
    async def create(self, track: Track) -> Track:
        raise NotImplementedError

    async def get_by_id(self, track_id: str) -> Optional[Track]:
        raise NotImplementedError

    async def list_all(self) -> list[Track]:
        raise NotImplementedError

    async def update(self, track_id: str, data: dict) -> Optional[Track]:
        raise NotImplementedError

    async def delete(self, track_id: str) -> bool:
        raise NotImplementedError
