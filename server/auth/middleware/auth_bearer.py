from fastapi import Request, HTTPException
from fastapi.security import HTTPBearer
from fastapi.security import HTTPAuthorizationCredentials
from auth.use_case.verify_token_usecase import VerifyAccessTokenUseCase

class AuthBearer(HTTPBearer):
    def __call__(request:Request):
        token = None

        cookie_token = request.cookie.get("access_token")
        if cookie_token:
            token = cookie_token
        else:
            try:
                credentials: HTTPAuthorizationCredentials = super().__call__(request)
                print(credentials)
                if credentials:
                    token = credentials.credentials
            except Exception as e:
                print(e)
                pass
        if not token:
            raise HTTPException(
                status_code=403,
                detail="Unauthorized: No token provided"
            )
        user = VerifyAccessTokenUseCase.execute(token)
        print(type(user))
        print(user)
        request.state.user = user
        return user

            

