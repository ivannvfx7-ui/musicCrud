from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from app.adapters.http.auth_router import get_current_user
from app.usecase.track_service import TrackService
from app.domain.track import Track
from app.di import get_track_service

router = APIRouter(prefix="/tracks", tags=["Tracks"])

@router.post("/", response_model=Track)
async def create_track(
    title: str,
    artist: str = "",
    duration: int = 0,
    genre: str = "",
    album: str = "",
    user=Depends(get_current_user),
    service: TrackService = Depends(get_track_service),
):
    return await service.create_track(title, artist, album, duration, genre)


@router.get("/", response_model=List[Track])
async def list_tracks(
    user=Depends(get_current_user),
    service: TrackService = Depends(get_track_service),
):
    return await service.list_tracks()


@router.get("/{track_id}", response_model=Track)
async def get_track(
    track_id: str,
    user=Depends(get_current_user),
    service: TrackService = Depends(get_track_service),
):
    track = await service.get_track(track_id)
    if not track:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Track not found")
    return track


@router.put("/{track_id}", response_model=Track)
async def update_track(
    track_id: str,
    data: dict,
    user=Depends(get_current_user),
    service: TrackService = Depends(get_track_service),
):
    updated = await service.update_track(track_id, data)
    if not updated:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Track not found")
    return updated


@router.delete("/{track_id}")
async def delete_track(
    track_id: str,
    user=Depends(get_current_user),
    service: TrackService = Depends(get_track_service),
):
    deleted = await service.delete_track(track_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Track not found")
    return {"ok": True, "deleted": track_id}
