import os
import shutil
from pathlib import Path
from typing import List
from sqlalchemy.orm import Session
from models.users_model import User
from models.files_model import File


UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


class UserService:

    @staticmethod
    def get_all(db: Session):
        return db.query(User).all()

    @staticmethod
    def get_by_id(db: Session, user_id: int):
        return db.query(User).filter(User.id == user_id).first()

    @staticmethod
    def update(db: Session, user_id: int, data: dict):
        user = db.query(User).filter(User.id == user_id).first()

        if not user:
            return None

        user.name = data["name"]
        user.gender = data["gender"]
        user.country = data["country"]
        user.CNIC = data["CNIC"]
        user.email = data["email"]

        db.commit()
        db.refresh(user)
        return user

    @staticmethod
    def delete(db: Session, user_id: int):
        user = db.query(User).filter(User.id == user_id).first()

        if not user:
            return False

        db.query(File).filter(File.customer_id == user_id).delete()
        db.delete(user)
        db.commit()
        return True

    @staticmethod
    def add(db: Session, name: str, email: str, country: str, cnic: str, gender: str, files: List):
        user = User(
            name=name,
            email=email,
            country=country,
            CNIC=cnic,
            gender=gender,
        )

        db.add(user)
        db.commit()
        db.refresh(user)

        saved_files = []

        for file in files:
            file_name, ext = os.path.splitext(file.filename)
            new_filename = f"{file_name}_{user.id}{ext}"
            file_path = UPLOAD_DIR / new_filename

            with open(file_path, "wb") as buffer:
                shutil.copyfileobj(file.file, buffer)

            db_file = File(
                name=new_filename,
                customer_id=user.id
            )
            db.add(db_file)
            db.commit()

            saved_files.append(file.filename)

        return {
            "user_id": user.id,
            "files": saved_files
        }