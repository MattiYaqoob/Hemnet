import jwt
from fastapi import Depends, HTTPException,status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBasic, HTTPBearer

from app.repositories.user.user_repositories import get_user_by_id
from app.utils.security import decode_access_token

bearer = HTTPBearer()

def get_current_user(credentials: HTTPAuthorizationCredentials= Depends(bearer)):
    try:
        user_id = decode_access_token(credentials.credentials)
    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
        )
    user = get_user_by_id(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User does not exist"
        )
    return user