"""
Pydantic schemas for user-related data
"""
from pydantic import BaseModel, EmailStr
from typing import List, Optional

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserCreate(BaseModel):
    email: EmailStr
    name: str
    password: str
    role: str
    store_ids: Optional[List[int]] = []

class UserResponse(BaseModel):
    id: int
    email: str
    name: str
    role: str
    stores: List[int]
    
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str


