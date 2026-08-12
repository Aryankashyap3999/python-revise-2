from fastapi import APIRouter, HTTPException, status

from schemas.user import (
    UserCreateRequest,
    UserUpdateRequest,
    UserResponse
)

from services import user_service


router = APIRouter(prefix="/users", tags=["Users"])


@router.post(
    "",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def create_user(user: UserCreateRequest):
    return user_service.create_user(user)

@router.get(
    "/{user_id}",
    response_model=UserResponse
)
def get_user(user_id: int):
    return user_service.get_user_by_id(user_id)

@router.put(
    "/{user_id}",
    response_model=UserResponse
)
def update_user(user_id: int, user_update: UserUpdateRequest):
    return user_service.update_user(user_id, user_update)

@router.delete(
    "/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_user(user_id: int):
    user_service.delete_user(user_id)