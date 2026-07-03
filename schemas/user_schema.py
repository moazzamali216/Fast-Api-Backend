from pydantic import BaseModel
from typing import Optional


class UserUpdate(BaseModel):
    id: int
    name: Optional[str] = None
    email: Optional[str] = None
    country: Optional[str] = None
    cnic: Optional[int] = None
    gender: Optional[str] = None


class UserDelete(BaseModel):
    id: int


class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    country: str
    CNIC: int
    gender: str

    class Config:
        from_attributes = True