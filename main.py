from fastapi import FastAPI

from db import engine
from models import Base

from routes.users import router as users_router
from routes.notes import router as notes_router

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(users_router)
app.include_router(notes_router)