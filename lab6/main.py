from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

todos = []

# Create Todo
@app.post("/todos")
def create_todo(todo: dict):
    todos.append(todo)
    return {"message": "Todo added"}

# Get Todos by user_id
@app.get("/todos/{user_id}")
def get_todos(user_id: int):
    user_todos = [t for t in todos if t["user_id"] == user_id]
    return user_todos