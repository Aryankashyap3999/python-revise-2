from pydantic import BaseModel, Field, EmailStr


class UserCreateRequest(BaseModel):
    name: str = Field(min_length=3, max_length=50)
    age: int = Field(gt=0, lt=150)
    email: EmailStr


class UserResponse(BaseModel):
    id: int
    name: str
    age: int
    email: EmailStr

class UserUpdateRequest(BaseModel):
    name: str | None = Field(default=None, min_length=3, max_length=50)
    age: int | None = Field(default=None, gt=0, lt=150)
    email: EmailStr | None = Field(default=None)