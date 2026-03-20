from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, schemas, database
from ..core.deps import get_current_user
from ..services import task_service

router = APIRouter(prefix="/api/v1")

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/tasks", response_model=schemas.TaskResponse)
def create_task(
    task: schemas.TaskCreate,
    user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return task_service.create_task(db, task.title, user.id)


@router.get("/tasks", response_model=list[schemas.TaskResponse])
def list_tasks(
    user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return db.query(models.Task).filter(models.Task.user_id == user.id).all()


@router.put("/tasks/{task_id}")
def update_task(
    task_id: int,
    user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    task = db.query(models.Task).filter(
        models.Task.id == task_id,
        models.Task.user_id == user.id
    ).first()

    if not task:
        raise HTTPException(status_code=404, detail="Task não encontrada")

    task.done = True
    db.commit()

    return task


@router.delete("/tasks/{task_id}")
def delete_task(
    task_id: int,
    user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    task = db.query(models.Task).filter(
        models.Task.id == task_id,
        models.Task.user_id == user.id
    ).first()

    if not task:
        raise HTTPException(status_code=404, detail="Task não encontrada")

    db.delete(task)
    db.commit()

    return {"message": "Task deletada"}