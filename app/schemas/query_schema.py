
"""
Pydantic schemas for assistant queries
"""
from pydantic import BaseModel
from typing import Optional, Dict, Any

class QueryRequest(BaseModel):
    query: str

class QueryResponse(BaseModel):
    summary: str
    data: Dict[str, Any]
    sources: list