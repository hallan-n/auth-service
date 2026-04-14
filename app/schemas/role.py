from pydantic import BaseModel


class CreateRoleRequest(BaseModel):
    name: str


class CreateRoleResponse(CreateRoleRequest):
    id: int


class GetRoleResponse(CreateRoleResponse): ...
