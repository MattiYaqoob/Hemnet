from fastapi import APIRouter, Depends, HTTPException,status
from starlette.status import HTTP_200_OK
from app.schemas.users.user_schemas import UserRoleUpdate, UserResponse
from app.dependencies.auth import requier_admin
from app.repositories.admin.admin_repositories import update_user_role



router = APIRouter(prefix="/admin", tags=["admin"],dependencies=[Depends(requier_admin)])


@router.patch("/{user_id}/role", response_model=UserResponse, status_code=HTTP_200_OK)
def change_role(user_id: int, data: UserRoleUpdate):
    user = update_user_role(user_id, data.role_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found"
        )
    return user