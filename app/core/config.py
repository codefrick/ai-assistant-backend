"""
Application configuration using Pydantic settings
"""
from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # Database
    DATABASE_URL: str = "sqlite:///./ai_assistant.db"
    
    # JWT
    JWT_SECRET: str
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440
    
    # Google Gemini AI
    GEMINI_API_KEY: str
    
    # External APIs
    UNIVERSITY_API_URL: str
    UNIVERSITY_API_KEY: str
    
    class Config:
        env_file = ".env"

settings = Settings()

