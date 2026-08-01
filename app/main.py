from fastapi import FastAPI

from app.api.video import router

app = FastAPI(
    title="Background Music API",
    version="1.0.0"
)

app.include_router(router)