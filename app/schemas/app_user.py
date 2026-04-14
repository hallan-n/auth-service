from pydantic import BaseModel, EmailStr, UUID4


class CreateAppUserRequest(BaseModel):
    email: EmailStr
    password: str


class CreateAppUserResponse(BaseModel):
    email: EmailStr
    public_id: UUID4
    role_id: int | None


class AuthAppUserRequest(BaseModel):
    email: EmailStr
    password: str


class GetAppUserResponse(CreateAppUserResponse): ...


class PutAppUserRequest(CreateAppUserResponse): ...


class PutAppUserResponse(CreateAppUserResponse): ...
