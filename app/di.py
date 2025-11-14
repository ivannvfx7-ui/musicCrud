from app.adapters.repo.mongo_track_repository import MongoTrackRepository
from app.usecase.genre_service import GenreService
from app.usecase.track_service import TrackService
from app.infrastructure.db import get_database


def get_track_service() -> TrackService:
    db = get_database()
    repo = MongoTrackRepository(db)
    return TrackService(repo)

def get_genre_service() -> GenreService:
    db = get_database()
    repo = MongoTrackRepository(db)
    return GenreService(repo)
