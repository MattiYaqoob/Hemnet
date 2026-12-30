# This schemas for users

from datetime import date, datetime
from http.client import ImproperConnectionState
from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    first_name: str = Field(min_length=1, max_length=15)
    last_name: str = Field(min_length=1, max_length=15)
    email: EmailStr
    date_of_birth: date | None = None
    password: str


class UserResponse(BaseModel):
    user_id: int
    role_id: int
    first_name: str
    last_name: str
    email: EmailStr
    date_of_birth: date | None = None
    created_at: datetime

class UserRoleUpdate(BaseModel):
    role_id: int = Field(ge=1, le=3)