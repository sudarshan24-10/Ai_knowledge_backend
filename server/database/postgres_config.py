from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from settings import config

DATABASE_URL = config["POSTGRES_DB_URL"]

class PostgresConfig:
    def __init__(self):
        self.engine = create_engine(DATABASE_URL)
        self.SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)
        self.Base = declarative_base()

    def get_db(self):
        return {
            "engine": self.engine,
            "SessionLocal": self.SessionLocal,
            "Base": self.Base
        }

