from typing import List
from app.domain.genre import GenreRepository
from app.domain.genre import Genre
from fastapi import HTTPException, status

class GenreService:
    def __init__(self, repo: GenreRepository):
        self.repo = repo

    async def create_genre(
            self,
            name: str,
            description: str,
    ) -> dict:
        genre = Genre(
            id=None,
            name=name,
            description=description
        )
        return self.repo.create(genre)

    async def list_genres(self) -> List[dict]:
        return self.repo.list_all()

    async def get_genre(self, genre_id: str) -> dict:
        self.repo.get_by_id(genre_id)

    async def update_genre(self, genre_id: str, data: dict) -> dict:
        return await self.repo.update(genre_id, data)

    async def delete_genre(self, genre_id: str) -> None:
        return await self.repo.delete(genre_id)
