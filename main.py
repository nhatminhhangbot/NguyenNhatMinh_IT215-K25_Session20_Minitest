from fastapi import FastAPI
from .database import Base, engine, get_db
from .routers import students

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(students.router)
