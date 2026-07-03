from fastapi import APIRouter, Depends, UploadFile, File, Form
from sqlalchemy.orm import Session
from typing import List
from dependencies import get_db
from schemas.user_schema import UserUpdate, UserDelete, UserResponse
from services.user_service import UserService


router = APIRouter(
    prefix="/users"
)


@router.get("/", response_model=List[UserResponse])
async def get_users(db: Session = Depends(get_db)):
    users = UserService.get_all(db)
    return users


@router.post("/update/")
async def update_user(data: UserUpdate, db: Session = Depends(get_db)):
    user = UserService.update(
        db,
        data.id,
        {
            "name": data.name,
            "gender": data.gender,
            "country": data.country,
            "CNIC": data.cnic,
            "email": data.email,
        },
    )

    if not user:
        return {"message": "User not found"}

    return {"message": "User updated successfully"}


@router.post("/delete/")
async def del_user(data: UserDelete, db: Session = Depends(get_db)):
    deleted = UserService.delete(db, data.id)

    if not deleted:
        return {"message": "User not found"}

    return {"message": "User deleted successfully"}


@router.post("/add/")
async def add_user(
    name: str = Form(...),
    email: str = Form(...),
    country: str = Form(...),
    cnic: str = Form(...),
    gender: str = Form(...),
    files: List[UploadFile] = File(...),
    db: Session = Depends(get_db)
):
    result = UserService.add(db, name, email, country, cnic, gender, files)

    return {
        "message": "User created with files",
        "user_id": result["user_id"],
        "files": result["files"]
    }