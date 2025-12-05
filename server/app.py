from fastapi import FastAPI
from uvicorn import run


def create_app() -> FastAPI:
    app = FastAPI(
    title="My FastAPI Application",
    version="1.0.0",
    description="easySearch backend.",
    docs_url="/docs",
    redoc_url="/redoc"
)

    @app.get("/")
    async def read_root():
        return {"message": "Hello, World!"}

    return app

app = create_app()



if __name__ == "__main__":
    run("backend.server.app:app", port = 8000, reload=True)