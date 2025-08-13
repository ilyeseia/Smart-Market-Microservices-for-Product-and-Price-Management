from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from app.models import Product
import os

MONGO_URI = os.getenv("MONGO_URI", "mongodb://produits-mongo:27017")

async def connect_db():
    client = AsyncIOMotorClient(MONGO_URI)
    db = client["produits_db"]
    await init_beanie(database=db, document_models=[Product])
