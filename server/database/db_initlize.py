from database.db_factory import DBFactory

def initialize_databases():

    postgres_db = DBFactory.create("postgres")
    # mongo_db = DBFactory.create("mongo")
    # vector_db_client = DBFactory.create("vector")
    
    return {
        "postgres": postgres_db,
        # "mongo": mongo_db,
        # "vector_db": vector_db_client
    }