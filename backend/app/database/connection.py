from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.pool import NullPool
from app.config import settings
import logging

logger = logging.getLogger(__name__)

_engine = None
_sessionmaker = None

async def init_db():
    """Initialize database engine and sessionmaker."""
    global _engine, _sessionmaker
    if _engine is not None:
        return

    _engine = create_async_engine(
        settings.DATABASE_URL,
        echo=settings.DEBUG,
        pool_size=settings.DATABASE_POOL_SIZE,
        max_overflow=settings.DATABASE_MAX_OVERFLOW,
        pool_pre_ping=True,
        pool_recycle=3600,
    )

    _sessionmaker = async_sessionmaker(
        _engine,
        class_=AsyncSession,
        expire_on_commit=False,
        autocommit=False,
        autoflush=False,
    )

    logger.info("Database engine initialized")

async def close_db():
    """Close database connections."""
    global _engine
    if _engine is not None:
        await _engine.dispose()
        _engine = None
        _sessionmaker = None
        logger.info("Database connections closed")

def get_session() -> AsyncSession:
    """Get a database session."""
    if _sessionmaker is None:
        raise RuntimeError("Database not initialized. Call init_db() first.")
    return _sessionmaker()

async def get_db():
    """FastAPI dependency for database session."""
    async with get_session() as session:
        try:
            yield session
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()