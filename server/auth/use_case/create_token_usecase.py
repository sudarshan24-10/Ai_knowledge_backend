from datetime import datetime, timedelta
from auth.utils.JWT_manager import create_jwt_token

class CreateAccessTokenUseCase:
    @staticmethod
    def execute( data: dict, expires_minutes: int = 60) -> str:
        payload = {
            "sub": data["id"],
            "role": data["role"],
            "exp": datetime.now() + timedelta(minutes=expires_minutes)
        }
        return create_jwt_token(payload)
