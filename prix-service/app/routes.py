from fastapi import APIRouter
from app.schemas import PrixModel
from app.models import Prix
from typing import List
from app.utils import check_produit_exists
from shared.common.utils import ResponseFormatter
from fastapi.responses import JSONResponse

router = APIRouter()

@router.post("/prix")
async def add_prix(prix: PrixModel):
    exists = await check_produit_exists(str(prix.produit_id))
    if not exists:
        return JSONResponse(
            status_code=404,
            content=ResponseFormatter.error("Produit inexistant", 404)
        )

    new_entry = await Prix.create(**prix.dict())
    return JSONResponse(
        status_code=201,
        content=ResponseFormatter.success(new_entry.dict(), "Prix ajouté avec succès")
    )

@router.get("/prix")
async def get_all_prix():
    prix_list = await Prix.find_all().to_list()
    return ResponseFormatter.success([p.dict() for p in prix_list])
