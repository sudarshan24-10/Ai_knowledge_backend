from database.db_initlize  import initialize_databases
from user.use_cases.create_user_usecase import CreateUserUseCase
from auth.use_case.hash_password_usecase import HashPasswordUseCase
from user.repository.postgres_repository import Db_operations
from user.schema.user_schema import (UserCreateSchema,UserResponseSchema)
from user.use_cases.login_user_usecase import LoginUserUsecase
from auth.use_case.verify_passsword_usecase import VerifyPasswordUseCase
from auth.use_case.create_token_usecase import CreateAccessTokenUseCase

class UserService:
    def __init__(self, session):
        self.db = Db_operations(session)
        self.login_user_usecase = LoginUserUsecase(self.db, CreateAccessTokenUseCase, VerifyPasswordUseCase )
        self.create_user_usecase = CreateUserUseCase(self.db, HashPasswordUseCase)


    async def create_user(self, user_data: UserCreateSchema) -> UserResponseSchema:
        try:
            new_user: UserResponseSchema = await self.create_user_usecase.execute(user_data)
            return new_user
        except Exception as e:
            raise e
    
    async def login_user(self, user_data: LoginUserUsecase):
        try:
            token_data: str = await self.login_user_usecase.execute(user_data)
            return token_data
        except Exception as e:
            raise e

        

