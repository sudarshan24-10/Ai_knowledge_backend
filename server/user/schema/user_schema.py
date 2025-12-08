from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional
from user.enums.country_code import CountryCodeEnum
from user.enums.user_role import UserRoleEnum

class UserBaseSchema(BaseModel):
    email: EmailStr = Field(..., description="User email (required)")
    full_name: str = Field(..., example="John Doe", min_length=3, max_length=50)
    phone_number: str = None
    country_code: CountryCodeEnum
    is_active: bool = Field(default=True)
    role : UserRoleEnum  = Field(default=UserRoleEnum.USER)
    created_at: Optional[datetime] = Field(default_factory=datetime.now)
    updated_at: Optional[datetime] = Field(default_factory=datetime.now)
    last_login: Optional[datetime] = None
    plan: str = Field(default="free")
    api_key: Optional[str] = None


class UserCreateSchema(UserBaseSchema):
    password: str = Field(..., min_length=6, max_length=20)
    
    model_config = {
        "from_attributes": True,  # Replaces orm_mode=True in Pydantic v2
        "json_schema_extra": {
            "example": {
                "email": "user@example.com",
                "password": "securepassword123",
                "full_name": "John Doe",
                "country_code": "US"
            }
        }
    }


class UserResponseSchema(UserBaseSchema):
    id: str
    
    model_config = {
        "from_attributes": True  # Replaces orm_mode=True in Pydantic v2
    }

class UserLoginSchema(BaseModel):
    email: EmailStr = Field(..., description="User email (required)")
    password: str = Field(..., description="User password (required)")

    model_config = {
        "json_schema_extra": {
            "example": {
                "email": "user@example.com",
                "password": "securepassword123"
            }
        }
    }

