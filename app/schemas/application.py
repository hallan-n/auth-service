from pydantic import BaseModel, UUID4


class CreateApplicationRequest(BaseModel):
    name: str


class CreateApplicationResponse(CreateApplicationRequest):
    public_id: UUID4


class GetApplicationResponse(CreateApplicationResponse): ...


class PutApplicationRequest(CreateApplicationResponse): ...


class PutApplicationResponse(CreateApplicationResponse): ...
