from fastapi import APIRouter
from pydantic import BaseModel, EmailStr

from app.service import register_user, login_user
from app.database import SessionLocal
from app.model import UserDB

router = APIRouter()

# ------------------ USER MODEL ------------------
class User(BaseModel):
    user_id: int
    name: str
    email: EmailStr
    password: str

# ------------------ REGISTER ------------------
@router.post("/register")
def register(user: User):
    return register_user(user)

# ------------------ LOGIN ------------------
@router.post("/login")
def login(email: str, password: str):
    return login_user(email, password)

# ------------------ GET USER (IMPORTANT) ------------------
@router.get("/users/{user_id}")
def get_user(user_id: int):
    db = SessionLocal()

    user = db.query(UserDB).filter(UserDB.user_id == user_id).first()

    db.close()

    if user:
        return {
            "user_id": user.user_id,
            "name": user.name,
            "email": user.email
        }

    return {"error": "User not found"}