from motor.motor_asyncio import AsyncIOMotorClient
from app.settings import settings

_client: AsyncIOMotorClient | None = None

async def init_mongo():
    global _client
    _client = AsyncIOMotorClient(settings.MONGO_URI)
    return _client

def get_mongo_client() -> AsyncIOMotorClient:
    assert _client is not None, "Mongo client not initialized"
    return _client

def mongo_db():
    return get_mongo_client()[settings.MONGO_DB]

async def close_mongo():
    if _client:
        _client.close()
