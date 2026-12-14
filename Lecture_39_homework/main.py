from fastapi import FastAPI
from schema import Priority, TaskStatus, TaskCreateRequest

app = FastAPI(title="My Task Management API", version="1.0.0")

@app.get("/")
def root():
    return {"message": "Welcome to the Task Management API!"}

@app.get("/tasks/options")
async def get_task_options():
    return {
        "priorities": Priority.__members__,
        "statuses": TaskStatus.__members__,
 }

@app.post("/tasks", status_code=201)
async def create_task(data: TaskCreateRequest):
    print(data)
    return {"message": "Task created successfully", 
            "data": data,
}




