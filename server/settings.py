from dotenv import load_dotenv
import os

config = {
   "POSTGRES_DB_URL": os.get("POSTGRES_DB_URL") or "postgresql://postgres:0250@localhost/easysearch_db", #use local host if not present in environment
}
