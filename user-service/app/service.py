users = []
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.model import UserDB
from passlib.context import CryptContext
from app.auth import create_access_token

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def hash_password(password: str):
    return pwd_context.hash(password)


def verify_password(plain, hashed):
    return pwd_context.verify(plain, hashed)


def register_user(user):
    db = SessionLocal()

    hashed_password = hash_password(user.password)

    db_user = UserDB(
        user_id=user.user_id,
        name=user.name,
        email=user.email,
        password=hashed_password
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    db.close()

    return {"message": "User registered successfully"}


def login_user(email, password):
    db = SessionLocal()

    user = db.query(UserDB).filter(UserDB.email == email).first()

    if user and verify_password(password, user.password):
        token = create_access_token({"sub": str(user.user_id)})
        db.close()
        return {
            "access_token": token,
            "token_type": "bearer"
        }

    db.close()
    return {"error": "Invalid credentials"}