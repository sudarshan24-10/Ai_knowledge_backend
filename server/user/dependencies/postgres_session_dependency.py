from fastapi import Request

async def get_db(request: Request):
    SessionLocal = request.app.state.dbs["postgres"]["SessionLocal"]
    async with SessionLocal() as session:
        yield session
