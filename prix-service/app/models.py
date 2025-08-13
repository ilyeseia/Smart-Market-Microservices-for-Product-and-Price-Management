from beanie import Document
from datetime import date

class Price(Document):
    product_id: str
    price: float
    currency: str
    date: date
