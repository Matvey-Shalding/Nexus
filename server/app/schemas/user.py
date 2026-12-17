from datetime import datetime
from typing import Annotated

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator

name = Annotated[str, Field(min_length=2, max_length=50)]

optional_name = Annotated[str | None, Field(min_length=2, max_length=50)]

password = Annotated[str, Field(min_length=6, max_length=20)]


class CreateUserRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    name: name

    email: EmailStr

    password: password


class LoginUserRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    email: EmailStr

    password: password


class UserResponse(BaseModel):
    id: int
    name: name
    email: EmailStr


class UpdateUserRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    name: optional_name = None
    email: EmailStr | None = None

    @field_validator("name", "email")
    @classmethod
    def reject_explicit_none(cls, v: str | None) -> str | None:
        if v is None:
            raise ValueError()

        return v


class UserProfileResponse(BaseModel):
    name: name
    email: EmailStr
    created_at: datetime
