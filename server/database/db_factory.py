from database.postgres_config import PostgresConfig
from database.mongo_db_config import MongoDBConfig 
from database.vector_config import VectorDBConfig

postgres = PostgresConfig()
mongo = MongoDBConfig()
vector_db = VectorDBConfig()

class DBFactory:
    @staticmethod
    def create(db_type: str):
        if db_type == "postgres":
            return postgres.get_db()
        elif db_type == "mongo":
            return mongo.get_db()
        elif db_type == "vector":
            return vector_db.get_client()
        else:
            raise ValueError(f"Unknown database type: {db_type}")



    