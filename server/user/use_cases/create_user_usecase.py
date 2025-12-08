from user.abstract_repository.db_repository import AbstractRepository
from user.schema.user_schema import (UserCreateSchema,UserResponseSchema)
from auth.use_case.hash_password_usecase import HashPasswordUseCase
class CreateUserUseCase:
    def __init__(self, db: AbstractRepository,hash_password:HashPasswordUseCase):
        self.user_repository = db
        self.hash_password = hash_password

    async def execute(self, user_data:UserCreateSchema)-> UserResponseSchema:
        try:
            password  = user_data.password
            print("RAW PASSWORD BEFORE HASH:", repr(password), type(password), len(password))
            hashed_password = self.hash_password.execute(password)
            user_data.password = hashed_password
            print(user_data)
            new_user:UserResponseSchema = await self.user_repository.create(user_data)
            return new_user
        except Exception as e:
            print(f"Error creating user: {e}")
            raise e