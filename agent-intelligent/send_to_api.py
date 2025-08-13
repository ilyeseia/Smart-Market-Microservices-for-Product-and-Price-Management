import httpx
from config import PRIX_SERVICE_URL


def send_price(produit_id, prix_info):
    payload = {
        "product_id": produit_id,
        "price": prix_info.get("prix"),
        "currency": prix_info.get("currency", "DZD"),
        "date": prix_info.get("date"),
    }
    try:
        r = httpx.post(PRIX_SERVICE_URL, json=payload, timeout=10)
        print(f"[+]{produit_id} -> {r.status_code}")
    except Exception as e:
        print(f"Erreur d'envoi: {e}")
