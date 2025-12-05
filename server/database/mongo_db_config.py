from motor.motor_asyncio import AsyncIOMotorClient
from server.settings import config

MONGO_DB_URL = config.get("MONGO_DB_URL", "mongodb://localhost:27017")

class MongoDBConfig:
    def __init__(self):
        self.client = AsyncIOMotorClient(MONGO_DB_URL)
        self.db = self.client["easysearch_db"]

    def get_db(self):
        return {
            "client": self.client,
            "db": self.db
        }