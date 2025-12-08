from passlib.context import CryptContext

class HashPasswordUseCase:
    pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

    @staticmethod
    def execute(password: str) -> str:
        return HashPasswordUseCase.pwd_context.hash(password)
