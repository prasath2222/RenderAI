from fastapi import APIRouter, Depends
from app.config import settings
from app.dependencies import verify_auth

router = APIRouter()

@router.get("/health", tags=["health"])
async def health_check():
    """Basic health check – returns service status."""
    return {
        "status": "ok",
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION,
    }

@router.get("/auth-health", tags=["health"])
async def auth_health_check(authenticated=Depends(verify_auth)):
    """Health check requiring authentication."""
    return {
        "status": "ok",
        "user": authenticated,
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION,
    }