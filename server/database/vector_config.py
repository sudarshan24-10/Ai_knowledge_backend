from qdrant_client import QdrantClient
from server.settings import config

QDRANT_URL = config.get("QDRANT_URL", "http://localhost:6333")

class VectorDBConfig:
    def __init__(self):
        self.client = QdrantClient(url=QDRANT_URL, api_key=None)

    def get_client(self):
        return self.client