from .. import models

def create_task(db, title, user_id):
    task = models.Task(title=title, user_id=user_id)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task