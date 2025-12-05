from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional
from enums.country_code import CountryCodeEnum


class UserBaseSchema(BaseModel):
    email: EmailStr = Field(..., description="User email (required)")
    full_name: str = Field(..., example="John Doe", min_length=3, max_length=50)
    
    phone_number: Optional[str] = Field(None)
    
    is_active: bool = Field(default=True)
    
    created_at: Optional[datetime] = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = Field(default_factory=datetime.utcnow)
    last_login: Optional[datetime] = None
    
    plan: str = Field(default="free")
    api_key: Optional[str] = None


class UserCreateSchema(BaseModel):
    email: EmailStr = Field(..., description="Required email for registration")
    full_name: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=6)
    phone_number: str = None
    country_code: [CountryCodeEnum] = Field(..., min_length=1, max_length=5)
    plan: str = Field(default="free")

    class Config:
        orm_mode = True


class UserResponseSchema(UserBaseSchema):
    id: str

    class Config:
        orm_mode = True
