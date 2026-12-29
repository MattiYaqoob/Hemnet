from fastapi import APIRouter, HTTPException, status

from app.schemas.users.auth_schemas import LoginRequest, TokenResponse
from app.services.user.auth_services import InvalidCredentials, login_user


router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=TokenResponse, status_code=status.HTTP_200_OK)
def login_endpoint(data: LoginRequest):
    try:
        return login_user(data)
    except InvalidCredentials:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )