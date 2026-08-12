import uuid
from fastapi import status
from fastapi import HTTPException

users = []


def create_user(user):
    user_data = user.model_dump()
    user_data["id"] = uuid.uuid4().int

    users.append(user_data)

    return user_data


def get_users():
    return users


def find_user_by_id(user_id):
    for user in users:
        if user["id"] == user_id:
            return user

    return None

def get_user_by_id(user_id: int):

    user = find_user_by_id(user_id)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return user

def update_user(user_id: int, user_update):
    user = find_user_by_id(user_id)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    updates = user_update.model_dump(exclude_unset=True)

    for key, value in updates.items():
        user[key] = value

    return user

def delete_user(user_id: int):

    user = find_user_by_id(user_id)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    users.remove(user)