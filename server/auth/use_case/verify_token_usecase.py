from auth.utils.jwt_manager import decode_jwt_token
from fastapi import HTTPException, status

class VerifyAccessTokenUseCase:
    @staticmethod
    def execute(token: str) -> dict:
        payload = decode_jwt_token(token)

        if payload is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid or expired token"
            )
        return payload
