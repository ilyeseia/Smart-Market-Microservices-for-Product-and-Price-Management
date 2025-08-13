from fastapi import APIRouter, HTTPException, status
from typing import List
from app.schemas import PriceCreate, PriceOut
from app.models import Price
from app.utils import check_produit_exists

router = APIRouter()

@router.get("/health")
async def health():
    return {"healthy": True}

@router.post("/prices", response_model=PriceOut, status_code=status.HTTP_201_CREATED)
async def add_price(price: PriceCreate):
    exists = await check_produit_exists(price.product_id)
    if not exists:
        raise HTTPException(status_code=404, detail="Product not found")
    doc = await Price.create(**price.dict())
    return PriceOut(id=str(doc.id), **price.dict())

@router.get("/prices", response_model=List[PriceOut])
async def get_all_prices():
    prices = await Price.find_all().to_list()
    return [PriceOut(id=str(p.id), product_id=p.product_id, price=p.price, currency=p.currency, date=p.date) for p in prices]
