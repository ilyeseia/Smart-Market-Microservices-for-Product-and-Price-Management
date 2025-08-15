from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from app.models import Prix
from shared.config.settings import get_database_url

async def connect_db():
    mongo_uri = get_database_url('prix')
    client = AsyncIOMotorClient(mongo_uri)
    db = client["prix_db"]
    await init_beanie(database=db, document_models=[Prix])
