from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import SessionLocal, engine, Base
import app.models.task  # Import the Task model

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

# Dependency to get a database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_root():
    return {"message": "Hola, Task Manager API"}

# Example route that uses the database session
@app.get("/items/")
def read_items(db: Session = Depends(get_db)):
    # Here you would typically query your database
    return {"message": "This route uses the database session."}