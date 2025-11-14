from pydantic import BaseModel
from typing import Optional


class Genre(BaseModel):
    id: Optional[str]
    name: str
    description: Optional[str] = None


class GenreRepository(BaseModel):
    async def create(self, track: Genre) -> Genre:
        raise NotImplementedError

    async def get_by_id(self, track_id: str) -> Optional[Genre]:
        raise NotImplementedError

    async def list_all(self) -> list[Genre]:
        raise NotImplementedError

    async def update(self, track_id: str, data: dict) -> Optional[Genre]:
        raise NotImplementedError

    async def delete(self, track_id: str) -> bool:
        raise NotImplementedError
