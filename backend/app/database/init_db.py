"""
Database initialization script – creates tables and TimescaleDB hypertables.
Run this once to set up the database schema.
"""

import asyncio
from sqlalchemy import text
from app.database.connection import init_db, get_session
from app.models import Base

async def create_tables():
    """Create all tables and TimescaleDB hypertables."""
    await init_db()
    async with get_session() as session:
        # Create tables
        await session.execute(text("CREATE EXTENSION IF NOT EXISTS timescaledb CASCADE;"))
        await session.commit()

        # Create tables using SQLAlchemy
        async with session.connection() as conn:
            await conn.run_sync(Base.metadata.create_all)

        # Convert candles to hypertable
        await session.execute(text(
            "SELECT create_hypertable('candles', 'time', if_not_exists => TRUE);"
        ))
        await session.commit()

        # Create indexes for performance
        await session.execute(text(
            "CREATE INDEX IF NOT EXISTS idx_candles_symbol_time ON candles (symbol, time DESC);"
        ))
        await session.execute(text(
            "CREATE INDEX IF NOT EXISTS idx_signals_signal_time ON signals (signal_time DESC);"
        ))
        await session.execute(text(
            "CREATE INDEX IF NOT EXISTS idx_prediction_logs_timestamp ON prediction_logs (timestamp DESC);"
        ))
        await session.commit()

        print("✅ Database tables created successfully")

if __name__ == "__main__":
    asyncio.run(create_tables())