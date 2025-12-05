from database.db_initlize  import initialize_databases
from abstract_repository import AbstractRepository
from user.use_cases.create_user_usecase import CreateUserUseCase
postres_db = initialize_databases().get("postgres")

class UserService:
    def __init__(self, Db: AbstractRepository):
        self.session = postres_db["postgres"]["SessionLocal"]
        self.db = Db(self.session)


    async def create_user(self, user_data: dict) -> dict:
        try:
            create_user_usecase = CreateUserUseCase(self.db)
            new_user = await create_user_usecase.execute(user_data)
            return new_user
        except Exception as e:
            print(f"Error in UserService.create_user: {e}")
            raise e

        

