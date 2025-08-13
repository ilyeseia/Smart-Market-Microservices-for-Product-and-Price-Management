from fastapi import APIRouter, HTTPException, status
from typing import List
from beanie import PydanticObjectId
from app.models import Product
from app.schemas import ProductCreate, ProductOut

router = APIRouter()

@router.get("/health")
async def health():
    return {"healthy": True}

@router.post("/products", response_model=ProductOut, status_code=status.HTTP_201_CREATED)
async def create_product(product: ProductCreate):
    doc = await Product.create(**product.dict())
    return ProductOut(id=str(doc.id), **product.dict())

@router.get("/products", response_model=List[ProductOut])
async def get_products():
    products = await Product.find_all().to_list()
    return [ProductOut(id=str(p.id), name=p.name, description=p.description) for p in products]

@router.get("/products/{id}", response_model=ProductOut)
async def get_product(id: PydanticObjectId):
    product = await Product.get(id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return ProductOut(id=str(product.id), name=product.name, description=product.description)
