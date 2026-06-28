from fastapi import APIRouter, Depends
from sqlalchemy import text
from app.config import settings
from app.dependencies import verify_auth
from app.database.connection import get_session

router = APIRouter()

@router.get("/health", tags=["health"])
async def health_check():
    return {
        "status": "ok",
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION,
    }

@router.get("/health/db", tags=["health"])
async def db_health_check():
    """Check database connectivity."""
    try:
        async with get_session() as session:
            await session.execute(text("SELECT 1"))
        return {"status": "ok", "database": "connected"}
    except Exception as e:
        return {"status": "error", "database": "disconnected", "detail": str(e)}

@router.get("/auth-health", tags=["health"])
async def auth_health_check(authenticated=Depends(verify_auth)):
    return {
        "status": "ok",
        "user": authenticated,
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION,
    }