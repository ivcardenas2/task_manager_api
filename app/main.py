from fastapi import FastAPI
from app.core.database import engine, Base
from app.routers import tasks
import app.models.task

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(tasks.router)

@app.get("/")
def read_root():
    return {"message": "Hola, Task Manager API"}
