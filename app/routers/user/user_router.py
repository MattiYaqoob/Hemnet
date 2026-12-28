from fastapi import APIRouter, HTTPException, status

from app.schemas.users.user_schemas import UserCreate, UserResponse
from app.services.user.user_services import EmailAlreadyExists, register_user  

router = APIRouter(prefix="/users", tags=["users"])


@router.post("", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user_endpoint(data: UserCreate):
    try:
        return register_user(data)
    except EmailAlreadyExists:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already exists",
        )



