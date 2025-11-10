"""
Main FastAPI application entry point
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.auth.routes import router as auth_router
from app.orchestrator.routes import router as orchestrator_router
from app.core.config import settings

app = FastAPI(
    title="AI Assistant API",
    description="Unified AI assistant for multi-system querying",
    version="1.0.0"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth_router, prefix="/auth", tags=["Authentication"])
app.include_router(orchestrator_router, prefix="/assist", tags=["AI Assistant"])

@app.get("/")
async def root():
    return {
        "message": "AI Assistant API",
        "status": "running",
        "version": "1.0.0"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"}


