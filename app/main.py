

from fastapi import FastAPI, HTTPException
from pymongo.errors import PyMongoError

from app.adapters.http import track_router, auth_router, genre_route
from app.infrastructure.db import get_database, get_client

app = FastAPI()

app.include_router(track_router.router)
app.include_router(auth_router.router)
app.include_router(genre_route.router)

@app.get("/health")
async def root():
    return {"status": "ok"}

@app.get("/health/db")
async def health_db():
    client = get_client()
    try:
        await client.admin.command("ping")
        _ = await get_database().list_collection_names()  # simple sanity check
        return {"db": "ok"}
    except PyMongoError as e:
        raise HTTPException(status_code=503, detail=f"db_unreachable: {str(e)}")