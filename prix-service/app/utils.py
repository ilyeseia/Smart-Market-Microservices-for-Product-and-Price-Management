from shared.common.utils import AsyncServiceClient
from shared.config.settings import get_service_url

async def check_produit_exists(produit_id: str) -> bool:
    produits_service_url = get_service_url("produits_service")
    client = AsyncServiceClient(produits_service_url)
    try:
        # We need to handle the response from the service.
        # The service now returns a ResponseFormatter object.
        response = await client.get(f"/produits/{produit_id}")
        return response.get("success", False)
    except Exception:
        return False
