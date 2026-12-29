"""Main API v1 router."""

from fastapi import APIRouter
from src.common.config import get_settings

settings = get_settings()

# Create main API router
api_router = APIRouter(prefix=settings.api_v1_prefix)

# Import and include sub-routers
from src.auth.router import router as auth_router

api_router.include_router(auth_router, prefix="/auth", tags=["Authentication"])


@api_router.get("/")
async def api_root():
    """API v1 root endpoint."""
    return {
        "message": "Seeker API v1",
        "version": "1.0.0",
        "available_endpoints": {
            "auth": "/auth - Authentication endpoints (register, login, logout)",
            "users": "/users - User management (coming soon)", 
            "quests": "/quests - Quest management (coming soon)",
            "rewards": "/rewards - Reward system (coming soon)",
            "social": "/social - Social features (coming soon)"
        }
    }