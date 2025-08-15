from sqlalchemy.orm import Session
from . import models
from .schemas.task import TaskCreate, TaskUpdate

def get_task(db: Session, task_id: int):
    return db.query(models.task.Task).filter(models.task.Task.id == task_id).first()

def get_tasks(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.task.Task).offset(skip).limit(limit).all()

def create_task(db: Session, task: TaskCreate):
    db_task = models.task.Task(title=task.title, description=task.description)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

def update_task(db: Session, task_id: int, task: TaskUpdate):
    db_task = get_task(db, task_id)
    if db_task:
        update_data = task.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_task, key, value)
        db.commit()
        db.refresh(db_task)
    return db_task

def delete_task(db: Session, task_id: int):
    db_task = get_task(db, task_id)
    if db_task:
        db.delete(db_task)
        db.commit()
    return db_task
