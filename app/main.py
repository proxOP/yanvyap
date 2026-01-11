from fastapi import FastAPI
from app.routes.pipeline import router

app = FastAPI(title="AI Trading Agent")

app.include_router(router)
