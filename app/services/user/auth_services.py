from sqlalchemy import Identity
from app.repositories.user.user_repositories import get_user_by_email
from app.schemas.users.auth_schemas import LoginRequest, TokenResponse
from app.utils.security import create_access_token, verify_password


class InvalidCredentials(Exception):
    pass

def login_user(data: LoginRequest) -> TokenResponse:
    user = get_user_by_email(data.email)
    if not user or not verify_password(data.password, user["password_hash"]):
        raise InvalidCredentials
    token = create_access_token(user["user_id"])
    return TokenResponse(access_token=token)