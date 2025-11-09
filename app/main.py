from contextlib import asynccontextmanager

from fastapi import FastAPI

from .config import get_settings
from .database import Base, engine
from .routers import auth, orders, products, users

settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title=settings.app_name, lifespan=lifespan)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(products.router)
app.include_router(orders.router)


@app.get("/", tags=["health"])
def read_root():
    return {"message": "API is up", "app": settings.app_name}
