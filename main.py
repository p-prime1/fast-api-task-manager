from fastapi import FastAPI, HTTPException, status
from schema import TaskResponse, TaskCreate, TaskUpdate
from crud import create_task as save, get_task, get_all_tasks, delete_task as delete, task_update
from uuid import UUID

app = FastAPI()

@app.get("/")
def root():
    return {"Message": "Hello World"}

@app.post("/tasks", response_model=TaskResponse)
def create_task(tasks: TaskCreate):
    result = tasks.model_dump()
    new_task = TaskResponse(**result)
    saved_task = save(new_task)
    return saved_task

@app.get("/tasks", response_model=list[TaskResponse])
def get_tasks():
    tasks = get_all_tasks()
    return tasks

@app.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task_by_id(task_id: UUID):
    task = get_task(task_id)
    if not task:
        raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found",
                )
    return task

@app.patch("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: UUID, update: TaskUpdate):
    result = update.model_dump(exclude_unset=True)  
    if not result:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Bad Request",
            )
    task = task_update(result, task_id)
    if task:
        return task
    raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
            )

@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: UUID): 
    result = delete(task_id)
    if not result:
        raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found",
                )
