from fastapi import FastAPI
from models.base import Base
from routes.auth import router as auth_router
from database.database import engine


app = FastAPI()

@app.get("/")
def root():
    return "hello"

app.include_router(auth_router,prefix="/auth")

Base.metadata.create_all(engine)