from fastapi import APIRouter, Depends, status
from typing import List

from app.adapters.http.auth_router import get_current_user
from app.domain.genre import Genre
from app.usecase.genre_service import GenreService
from app.di import get_genre_service

router = APIRouter(prefix="/genres", tags=["Genres"])


@router.post("/", response_model=Genre, status_code=status.HTTP_201_CREATED)
async def create_genre(
        name: str,
        description: str,
        service: GenreService = Depends(get_genre_service),
        user=Depends(get_current_user),
):
    return await service.create_genre(name, description)


@router.get("/", response_model=List[Genre])
async def list_genres(service: GenreService = Depends(get_genre_service), user=Depends(get_current_user),):
    return await service.list_genres()


@router.get("/{genre_id}", response_model=Genre)
async def get_genre(genre_id: str, service: GenreService = Depends(get_genre_service), user=Depends(get_current_user),):
    return await service.get_genre(genre_id)


@router.put("/{genre_id}", response_model=Genre)
async def update_genre(genre_id: str, data: dict, service: GenreService = Depends(get_genre_service), user=Depends(get_current_user),):
    return await service.update_genre(genre_id, data)


@router.delete("/{genre_id}")
async def delete_genre(genre_id: str, service: GenreService = Depends(get_genre_service), user=Depends(get_current_user),):
    return await service.delete_genre(genre_id)
