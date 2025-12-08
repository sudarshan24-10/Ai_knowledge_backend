from sqlalchemy import Column, String, DateTime, Boolean, Enum
from sqlalchemy.sql import func
from database.postgres_base import Base
import uuid
from user.enums.country_code import CountryCodeEnum
from user.enums.user_role import UserRoleEnum

class UserModel(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    email = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    phone_number = Column(String, unique=True, nullable=False)
    country_code = Column(Enum(CountryCodeEnum), nullable=False)
    full_name = Column(String, nullable=False)
    role = Column(Enum(UserRoleEnum), default=UserRoleEnum.USER, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, onupdate=func.now(), server_default=func.now())
    last_login = Column(DateTime, nullable=True)
    plan = Column(String, default="free")
    api_key = Column(String, nullable=True)
