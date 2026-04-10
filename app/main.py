from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.routers import orders, mocks
from app.database import init_db
from app.temporal_client import TemporalManager

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    await TemporalManager.connect()
    yield

app = FastAPI(lifespan=lifespan, title="Ecommerce Temporal Demo", version="1.0")

app.include_router(orders.router)
app.include_router(mocks.router)

@app.get("/")
async def root():
    return {"message": "API is running!"}

