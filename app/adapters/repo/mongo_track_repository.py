from app.domain.track import Track, TrackRepository
from motor.motor_asyncio import AsyncIOMotorDatabase
from bson import ObjectId


class MongoTrackRepository(TrackRepository):
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db["tracks"]

    def _doc_to_track(self, doc) -> Track:
        return Track(
            id=str(doc["_id"]),
            title=doc["title"],
            artist=doc.get("artist"),
            album=doc.get("album"),
            duration=doc.get("duration"),
            genre=doc.get("genre"),
            created_at=doc["created_at"],
            updated_at=doc["updated_at"],
        )

    async def create(self, track: Track) -> Track:
        doc = track.__dict__.copy()
        doc.pop("id", None)
        result = await self.collection.insert_one(doc)
        track.id = str(result.inserted_id)
        return track

    async def get_by_id(self, track_id: str):
        doc = await self.collection.find_one({"_id": ObjectId(track_id)})
        return self._doc_to_track(doc) if doc else None

    async def list_all(self):
        tracks = []
        async for doc in self.collection.find().sort("created_at", -1):
            tracks.append(self._doc_to_track(doc))
        return tracks

    async def update(self, track_id: str, data: dict):
        result = await self.collection.find_one_and_update(
            {"_id": ObjectId(track_id)},
            {"$set": data},
            return_document=True,
        )
        return self._doc_to_track(result) if result else None

    async def delete(self, track_id: str):
        result = await self.collection.delete_one({"_id": ObjectId(track_id)})
        return result.deleted_count > 0
