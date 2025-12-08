from auth.use_case.verify_passsword_usecase import VerifyPasswordUseCase
from auth.use_case.create_token_usecase import CreateAccessTokenUseCase
from user.abstract_repository.db_repository import AbstractRepository
from fastapi import HTTPException
from user.schema.user_schema import UserLoginSchema
class LoginUserUsecase:
    def __init__(self, repository: AbstractRepository, token_usecase: CreateAccessTokenUseCase, verify_password: VerifyPasswordUseCase):
        self.repository = repository
        self.token_usecase = token_usecase
        self.verify_password = verify_password

    async def execute(self, user_data: UserLoginSchema):
        try:
            email = user_data.email
            password = user_data.password

            # Fetch full user object including hashed password
            user_model = await self.repository.get({"email": email})
            if not user_model:
                raise HTTPException(status_code=401, detail="Invalid credentials")

            # Verify password
            self.verify_password.execute(password, user_model.password)

            # Create token
            token = self.token_usecase.execute({"id": user_model.id, "role": user_model.role.value})

            return token

        except Exception as e:
            raise e
