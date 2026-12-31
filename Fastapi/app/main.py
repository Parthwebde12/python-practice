from fastapi import FastAPI
from app.schemas import UserCreate

app = FastAPI()

@app.post("/users")
def create_user(user: UserCreate):
    return {
        "message": "User created successfully",
        "user": user
    }


@app.post("/status", status_code=201)
def create_user_with_status(user: UserCreate):
    return {
        "message": "User created",
        "user": user
    }