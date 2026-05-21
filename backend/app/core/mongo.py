from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie

from app.core.config import settings


async def init_mongo():
    """Initialize Motor client and Beanie ODM."""
    if not settings.MONGODB_URI:
        raise ValueError("MONGODB_URI not configured in environment")
    
    client = AsyncIOMotorClient(settings.MONGODB_URI)
    db = client.get_default_database()

    # Import here to avoid circular imports at module import time
    from app.mongo_models.journal import JournalDocument

    await init_beanie(database=db, document_models=[JournalDocument])

    return client
