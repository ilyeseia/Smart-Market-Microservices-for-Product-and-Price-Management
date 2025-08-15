from fastapi import APIRouter, HTTPException
from app.models import Produit
from app.schemas import ProduitModel
from typing import List
from beanie import PydanticObjectId
from shared.common.utils import ResponseFormatter
from fastapi.responses import JSONResponse

router = APIRouter()

@router.post("/produits")
async def create_produit(produit: ProduitModel):
    new_produit = await Produit.create(**produit.dict())
    return JSONResponse(
        status_code=201,
        content=ResponseFormatter.success(new_produit.dict(), "Produit créé avec succès")
    )

@router.get("/produits")
async def get_produits():
    produits = await Produit.find_all().to_list()
    return ResponseFormatter.success([p.dict() for p in produits])

@router.get("/produits/{id}")
async def get_produit(id: PydanticObjectId):
    produit = await Produit.get(id)
    if not produit:
        return JSONResponse(
            status_code=404,
            content=ResponseFormatter.error("Produit non trouvé", 404)
        )
    return ResponseFormatter.success(produit.dict())
