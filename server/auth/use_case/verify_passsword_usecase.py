from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class VerifyPasswordUseCase:
    pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
    @staticmethod
    def execute(plain_password: str, hashed_password: str) -> bool:
        return pwd_context.verify(plain_password, hashed_password)
