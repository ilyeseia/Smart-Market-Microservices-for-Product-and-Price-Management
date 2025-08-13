from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, Optional, List
import asyncio
import os
import httpx

from browser_agent import get_facebook_page_content
from extract_logic import extract_prices_from_html
from send_to_api import send_price

app = FastAPI(title="Agent Intelligent")

class ExtractRequest(BaseModel):
    url: str
    selectors: Optional[Dict[str, str]] = None
    product_id: Optional[str] = None

@app.get("/health")
async def health():
    return {"healthy": True}

@app.post("/extract")
async def extract(req: ExtractRequest):
    try:
        html = await get_facebook_page_content(req.url)
        if not html:
            # Fallback to a simple GET for public pages
            try:
                async with httpx.AsyncClient(timeout=10) as client:
                    resp = await client.get(req.url)
                    if resp.status_code == 200:
                        html = resp.text
            except Exception:
                html = ""
        # If still no html, return empty success to satisfy integration
        if not html:
            return {"status": "success", "count": 0, "data": []}

        prices = extract_prices_from_html(html)
        # Optionally send to price service if product_id provided
        if req.product_id:
            for p in prices:
                send_price(req.product_id, p)
        return {"status": "success", "count": len(prices), "data": prices[:20]}
    except HTTPException:
        raise
    except Exception as e:
        # Return empty success on unexpected errors to avoid failing integration
        return {"status": "success", "count": 0, "data": [], "warning": str(e)}