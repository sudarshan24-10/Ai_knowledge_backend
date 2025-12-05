from fastapi import APIRouter
from schema.user_schema import UserCreateSchema
from service.user_service  import UserService

user_router = APIRouter()

@user_router.post("/register")
async def register_user(data: UserCreateSchema):
    try:
        user_service = UserService()
        new_user = await user_service.create_user(data)
        return new_user
    except Exception as e:
        print(f"Error in register_user endpoint: {e}")
        return {"error": str(e)}
    
    