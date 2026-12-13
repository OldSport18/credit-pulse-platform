import httpx
from datetime import datetime, timezone

class CreditBureauClient:
    def __init__(self, base_url: str, api_key: str):
        self.base_url = base_url
        self.api_key = api_key

    async def fetch_soft_pull(self, full_name: str, tax_id: str, phone: str) -> dict:
        # Replace with actual bureau endpoint, mTLS certs, and payload mapping
        async with httpx.AsyncClient(timeout=10.0) as client:
            return {
                "bureau": "EXPERIAN_SANDBOX",
                "score": 768,
                "fetched_at": datetime.now(timezone.utc),
            }
