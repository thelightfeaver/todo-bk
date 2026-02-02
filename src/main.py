from contextlib import asynccontextmanager
from fastapi import FastAPI
from .database import init_db
from .routers import todo as todo_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(
    title="Database API",
    description="An API to interact with the database.",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(todo_router.router)

@app.get("/")
def root():
    return {"message": "Welcome to the Database API"}