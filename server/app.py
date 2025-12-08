from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from uvicorn import run
from user.models.user_model import UserModel
from user.routes.user_router import user_router
from database.db_initlize import initialize_databases

        

def create_app() -> FastAPI:
    app = FastAPI(
        title="My FastAPI Application",
        version="1.0.0",
        description="easySearch backend.",
        docs_url="/docs",
        redoc_url="/redoc"
    )
    
    # Add CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  
        allow_credentials=True,
        allow_methods=["*"],  
        allow_headers=["*"],  
    )

    @app.get("/")
    async def read_root():
        return {"message": "Hello, World!"}
    
    app.include_router(user_router, prefix="/api/users", tags=["Users"])

    return app

app = create_app()


@app.on_event("startup")
async def startup_event():
    dbs = initialize_databases()
    app.state.dbs = dbs
    postgres = dbs["postgres"]
    async with postgres["engine"].begin() as conn:
        print("REGISTERED TABLES:", postgres["Base"].metadata.tables.keys())
        await conn.run_sync(postgres["Base"].metadata.create_all)
    print("Posgtess initialized successfully _____")

@app.on_event("shutdown")
async def shutdown_event():
    postgres = app.state.dbs["postgres"]
    engine  = postgres["engine"]
    await engine.dispose()
    print("postgres Db connection closed___")





if __name__ == "__main__":
    run("backend.server.app:app", port = 8000, reload=True)