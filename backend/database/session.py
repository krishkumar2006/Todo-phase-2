from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession
from backend.database.engine import AsyncSessionLocal

async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    """Dependency to get database session"""
    async with AsyncSessionLocal() as session:
        yield session