from pydantic import BaseModel

class ProductCreate(BaseModel):
    name: str
    description: str

class ProductOut(ProductCreate):
    id: str
