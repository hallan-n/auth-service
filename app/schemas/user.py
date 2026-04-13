from pydantic import BaseModel, Field, UUID4, EmailStr


class CreateUserRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=6)


class CreateUserResponse(BaseModel):
    email: EmailStr
    public_id: UUID4


class GetUserResponse(BaseModel):
    email: EmailStr
    public_id: UUID4


class LoginRequest(CreateUserRequest): ...
