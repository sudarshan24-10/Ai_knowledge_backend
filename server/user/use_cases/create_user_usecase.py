from abstract_repository import AbstractRepository
class CreateUserUseCase:
    def __init__(self, db: AbstractRepository):
        self.user_repository = db

    async def execute(self, user_data):
        try:
            new_user = await self.user_repository.create(user_data)
            return new_user
        except Exception as e:
            print(f"Error creating user: {e}")
            raise e