from fastapi import APIRouter, HTTPException

from db import  SessionLocal
from models import User 
from auth import (
    hash_password,
    verify_password,
    create_access_token,
    get_user_id_from_header
)

router = APIRouter()



@router.get("/users")
def get_users():
    db = SessionLocal()

    users = db.query(User).all()

    db.close()

    return users
@router.get("/users/{user_id}")
def get_user_by_id(user_id: int):

    db = SessionLocal()

    user = db.query(User)\
             .filter(User.id == user_id)\
             .first()

    if user is None:

        db.close()

        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    db.close()

    return user
@router.post("/users")
def create_user(
    name: str,
    email: str,
    password: str
):
    db = SessionLocal()

    hashed_password = hash_password(password)

    user = User(
        name=name,
        email=email,
        password_hash=hashed_password
    )

    db.add(user)

    db.commit()

    db.refresh(user)

    db.close()

    return {
        "message": "User created successfully"
    }
@router.post("/login")
def login(
    email: str,
    password: str
):
    db = SessionLocal()

    user = db.query(User)\
             .filter(User.email == email)\
             .first()

    if user is None:

        db.close()

        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if not verify_password(
        password,
        user.password_hash
    ):

        db.close()

        raise HTTPException(
            status_code=400,
            detail="Invalid password"
        )

    token = create_access_token(
        {"user_id": user.id}
    )

    db.close()

    return {
        "access_token": token,
        "token_type": "bearer"
    }
@router.put("/users")
def update_user(
    new_name: str,
    authorization: str
):
    db = SessionLocal()

    user_id = get_user_id_from_header(
     authorization
     )

    user = db.query(User)\
             .filter(User.id == user_id)\
             .first()

    if user is None:

        db.close()

        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    user.name = new_name

    db.commit()

    db.close()

    return {
        "message": "User updated successfully"
    }
@router.delete("/users")
def delete_user(
    authorization: str
):
    db = SessionLocal()
    user_id = get_user_id_from_header(
      authorization
     )

    user = db.query(User)\
             .filter(User.id == user_id)\
             .first()

    if user is None:

        db.close()

        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    db.delete(user)

    db.commit()

    db.close()

    return {
        "message": "User deleted successfully"
    }