"""
University API Adapter - Handles training and educational content
"""
import httpx
from typing import Dict, Any
from app.core.config import settings

class UniversityAdapter:
    """Adapter for University training and recipes API"""
    
    def __init__(self):
        self.base_url = settings.UNIVERSITY_API_URL
        self.api_key = settings.UNIVERSITY_API_KEY
        self.timeout = 30.0
    
    def _get_headers(self) -> Dict[str, str]:
        return {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
    
    async def get_training_modules(self, store_id: int) -> Dict[str, Any]:
        """Get available training modules"""
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.get(
                    f"{self.base_url}/training/modules",
                    headers=self._get_headers(),
                    params={"store_id": store_id}
                )
                response.raise_for_status()
                return response.json()
        except Exception as e:
            return {"error": str(e), "status": "failed"}
    
    async def get_recipes(self, category: str = None) -> Dict[str, Any]:
        """Get recipes"""
        try:
            params = {}
            if category:
                params["category"] = category
            
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.get(
                    f"{self.base_url}/recipes",
                    headers=self._get_headers(),
                    params=params
                )
                response.raise_for_status()
                return response.json()
        except Exception as e:
            return {"error": str(e), "status": "failed"}


