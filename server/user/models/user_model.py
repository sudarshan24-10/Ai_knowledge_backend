from sql_alchemy import Column, String, DateTime
from sql_alchemy import Base
from datetime import datetime
import uuid

class UserModel(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    email = Column(String, unique=True, nullable=False)
    phone_number = Column(String, unique=True, nullable=True)
    full_name = Column(String, nullable=False)
    is_active = Column(String, default="true")
    created_at = Column(DateTime, default=datetime.now())
    updated_at = Column(DateTime, default=datetime.now(), onupdate=datetime.now())
    last_login = Column(DateTime, nullable=True)
    plan = Column(String, default="free")
    api_key = Column(String, nullable=True)
