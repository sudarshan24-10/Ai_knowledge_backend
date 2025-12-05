from abstract_repository import AbstractRepository

class Db_operations(AbstractRepository):
    def __init__(self, db_session):
        self.db_session = db_session
    def create(self, data):
        pass


    def get(self, id):
        # Implementation for retrieving a user from Postgres
        pass

    def update(self, id, data):
        # Implementation for updating a user in Postgres
        pass

    def delete(self, id):
        # Implementation for deleting a user from Postgres
        pass