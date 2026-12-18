from uuid import UUID
from schema import TaskResponse
from database import SessionLocal, Task

def create_task(task: TaskResponse):
    with SessionLocal() as session:
        new_task = Task(
                id = task.id,
                title = task.title,
                description = task.description,
                completed = task.completed
                )
        session.add(new_task)
        session.commit()
    return(task.model_dump())

def get_task(id: UUID):
    with SessionLocal() as session:
        task = session.get(Task, id)
    if task:
        task_response = TaskResponse.model_validate(task)
        return(task_response)
    return None
    

def delete_task(id: UUID):
    with SessionLocal() as session:
        task = session.get(Task, id)
        if not task:
            return None
        session.delete(task)
        session.commit()
    return True

def get_all_tasks():
    with SessionLocal() as session:
        table = session.scalars(select(Task)).all()
        table = [TaskResponse.model_validate(i) for i in table]
        return table

def task_update(task: dict, task_id: UUID):
    with SessionLocal() as session:
        task_db = session.get(Task, task_id)
        if not task_db:
            return None
        for key, value in task.items():
            setattr(task_db, key, value)
        session.commit()
        response = TaskResponse.model_validate(task_db)
        return response
