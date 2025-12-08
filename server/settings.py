from dotenv import load_dotenv
import os

config = {
   "POSTGRES_DB_URL": os.getenv("POSTGRES_DB_URL") or "",
   "JWT_SECRET": os.getenv("JWT_SECRET") or "somesecret"
}
