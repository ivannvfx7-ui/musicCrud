from app.domain.track import Track, TrackRepository
from datetime import datetime


class TrackService:
    def __init__(self, repo: TrackRepository):
        self.repo = repo

    async def create_track(self, title: str, artist: str, album: str = "", duration: int = 0, genre: str = "") -> Track:
        track = Track(
            id=None,
            title=title,
            artist=artist,
            album=album,
            duration=duration,
            genre=genre,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow(),
        )
        return await self.repo.create(track)

    async def get_track(self, track_id: str):
        return await self.repo.get_by_id(track_id)

    async def list_tracks(self):
        return await self.repo.list_all()

    async def update_track(self, track_id: str, data: dict):
        data["updated_at"] = datetime.utcnow()
        return await self.repo.update(track_id, data)

    async def delete_track(self, track_id: str):

        return await self.repo.delete(track_id)
