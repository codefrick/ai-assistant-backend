"""
Auth-related models and token payload
"""
from pydantic import BaseModel
from typing import List, Optional

class TokenPayload(BaseModel):
    sub: str  # user_id
    role: str
    stores: List[int]
    exp: Optional[int] = None
