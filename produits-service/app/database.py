from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from app.models import Produit
from shared.config.settings import get_database_url

async def connect_db():
    mongo_uri = get_database_url('produits')
    client = AsyncIOMotorClient(mongo_uri)
    db = client["produits_db"]
    await init_beanie(database=db, document_models=[Produit])
