from user.abstract_repository.db_repository import AbstractRepository
from user.schema.user_schema import UserCreateSchema, UserResponseSchema
from user.models.user_model import UserModel
from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError


class Db_operations(AbstractRepository):
    def __init__(self, db_session):
        self.db_session = db_session


    async def create(self, user_data: UserCreateSchema) -> UserResponseSchema:
        try:
            user = user_data.model_dump()

            new_user = UserModel(**user)

            self.db_session.add(new_user)

            await self.db_session.flush()
            await self.db_session.commit()
            await self.db_session.refresh(new_user)
            print(new_user)
            return self.convert(new_user)

        except SQLAlchemyError as e:
            await self.db_session.rollback()
            print(f"DB Error: {e}, type: {type(e)}")
            raise e

        except Exception as e:
            print(f"Unexpected error {e}, type: {type(e)}")
            raise e


    async def get(self, data: dict)->UserResponseSchema:
        try:
            query = None
            if "email" in data:
                query =  select(UserModel).where(UserModel.email == data["email"])
            elif "id" in data:
                query =  select(UserModel).where(UserModel.id == data["id"])
            else:
                raise HTTPException(status_code = 409, detail={f"need id or email"})

            data = await self.db_session.execute(query)
            user = data.scalar_one_or_none()
            if not user:
                raise ValueError("User not found")
            return user
        except SQLAlchemyError as e:
            raise e
        except Exception as e:
            raise e

    def update(self, id, data):
        pass

    def delete(self, id):
        pass


    def convert(self, data):
        return UserResponseSchema(
            id=data.id,
            email=data.email,
            phone_number=data.phone_number,
            full_name=data.full_name,
            country_code=data.country_code,
            role=data.role.value,
            is_active=data.is_active,
            plan=data.plan,
            last_login=data.last_login,
            api_key=data.api_key
        )
