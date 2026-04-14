from database import get_db
from fastapi import Depends, APIRouter, HTTPException
from models import Role, Application, User
from sqlalchemy.orm import Session
from schemas.common import ResponseMessage
from schemas.role import CreateRoleRequest, CreateRoleResponse, GetRoleResponse
from security import get_current_owner
from pydantic import UUID4

route = APIRouter(prefix="/role", tags=["Regras"])


@route.get(
    "/{application_public_id}",
    response_model=GetRoleResponse | list[GetRoleResponse],
)
def get_role(
    application_public_id: UUID4,
    id: int = None,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_owner),
):
    if id:
        return (
            db.query(Role)
            .join(Application)
            .filter(
                Application.owner_id == user.id,
                Application.public_id == application_public_id,
                Role.id == id,
            )
            .first()
        )

    return (
        db.query(Role)
        .join(Application)
        .filter(
            Application.owner_id == user.id,
            Application.public_id == application_public_id,
        )
        .all()
    )


@route.post("/{application_public_id}", response_model=CreateRoleResponse)
def create_role(
    role: CreateRoleRequest,
    application_public_id: UUID4,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_owner),
):
    has_application = (
        db.query(Application)
        .filter(
            Application.owner_id == user.id,
            Application.public_id == application_public_id,
        )
        .first()
    )
    if not has_application:
        raise HTTPException(404, "Aplicação não encontrada")

    new_role = Role(name=role.name, application_id=has_application.id)
    db.add(new_role)
    db.commit()
    db.refresh(new_role)
    return new_role


@route.put("/{application_public_id}", response_model=CreateRoleResponse)
def update_role(
    role: CreateRoleResponse,
    application_public_id: UUID4,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_owner),
):
    has_application = (
        db.query(Application)
        .filter(
            Application.owner_id == user.id,
            Application.public_id == application_public_id,
        )
        .first()
    )

    if not has_application:
        raise HTTPException(404, "Aplicação não encontrada")

    has_role = (
        db.query(Role)
        .join(Application)
        .filter(Application.owner_id == user.id, Role.id == role.id)
        .first()
    )

    if not has_role:
        raise HTTPException(404, "Regra não encontrada")

    has_role.name = role.name

    db.commit()
    db.refresh(has_role)
    return has_role


@route.delete("/{application_public_id}", response_model=ResponseMessage)
def delete_role(
    id: int,
    application_public_id: UUID4,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_owner),
):
    has_application = (
        db.query(Application)
        .filter(
            Application.owner_id == user.id,
            Application.public_id == application_public_id,
        )
        .first()
    )

    if not has_application:
        raise HTTPException(404, "Aplicação não encontrada")

    has_role = (
        db.query(Role)
        .join(Application)
        .filter(Application.owner_id == user.id, Role.id == id)
        .first()
    )

    if not has_role:
        raise HTTPException(404, "Regra não encontrada")

    db.delete(has_role)
    db.commit()
    return ResponseMessage(message="Regra deletada com sucesso!")
