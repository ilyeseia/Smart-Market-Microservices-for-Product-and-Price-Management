from pydantic import BaseModel
from datetime import date

class PriceCreate(BaseModel):
    product_id: str
    price: float
    currency: str
    date: date

class PriceOut(PriceCreate):
    id: str
