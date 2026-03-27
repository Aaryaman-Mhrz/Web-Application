from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

users = []

# Register API
@app.post("/register")
def register(user: dict):
    users.append(user)
    return {"message": "User registered successfully"}

# Login API
@app.post("/login")
def login(user: dict):
    for u in users:
        if u["email"] == user["email"] and u["password"] == user["password"]:
            return {"message": "Login successful"}
    return {"message": "Invalid credentials"}