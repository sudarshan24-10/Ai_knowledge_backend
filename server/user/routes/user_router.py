from fastapi import APIRouter, Depends, HTTPException, Request, Response
from user.schema.user_schema import (UserCreateSchema,UserResponseSchema, UserLoginSchema)
from user.service.user_service  import UserService
from user.dependencies.postgres_session_dependency import get_db


user_router = APIRouter()

@user_router.post("/register", response_model=UserResponseSchema)
async def register_user(data: UserCreateSchema, session = Depends(get_db)):
    try:
        user_service = UserService(session)
        new_user = await user_service.create_user(data)
        return new_user

    except Exception as e:
        print(f"Error in register_user endpoint: {e}")
        raise HTTPException(status_code=400, detail=str(e))

@user_router.post("/login")
async def login(
    data: UserLoginSchema,
    request: Request,
    response: Response,
    session = Depends(get_db)
):
    try:
        user_service = UserService(session)
        token = await user_service.login_user(data)

        response.set_cookie(
            key="access_token",
            value=token,
            httponly=True,
            secure=False,
            samesite="lax",
        )

        return {"message": "Login successful", "access_token": token}

    except Exception as e:
        print(e)
        raise HTTPException(status_code=500, detail=str(e))



    
    