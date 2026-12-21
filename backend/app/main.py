from contextlib import asynccontextmanager

from fastapi import FastAPI

from app import models  # noqa: F401  (makes sure tables are registered)
from app.database import Base, engine
from app.routers import auth, hr, users


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)  # creates tables if they don't exist
    yield


app = FastAPI(title="Smart Company Helpdesk Assistant", lifespan=lifespan)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(hr.router)


@app.get("/")
def health_check():
    return {"status": "ok"}