
from turtle import reset

from fastapi import HTTPException

from app.repositories.user.user_repositories import create_user, get_user_by_email
from app.schemas.users.user_schemas import UserCreate
from app.utils.security import hash_password

class EmailAlreadyExists(Ellipsis):
    pass


def register_user(data: UserCreate):
   existing_user = get_user_by_email(data.email)
   if existing_user:
       raise EmailAlreadyExists()
   