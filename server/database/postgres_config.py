from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from database.postgres_base import Base
from settings import config

DATABASE_URL = config["POSTGRES_DB_URL"]  # async URL


class PostgresConfig:
    def __init__(self):
        self.engine = create_async_engine(
            DATABASE_URL,
            echo=True,
            future=True
        )
        self.SessionLocal = sessionmaker(
            bind=self.engine,
            expire_on_commit=False,
            class_=AsyncSession
        )

    def get_db(self):
        return {
            "engine": self.engine,
            "SessionLocal": self.SessionLocal,
            "Base": Base
        }

    async def create_tables(self):
        """Create all tables in the database"""
        async with self.engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)

# Create a single instance
postgres_config = PostgresConfig()
