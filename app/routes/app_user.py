from schemas.app_user import CreateAppUserRequest, CreateAppUserResponse
from database import get_db
from fastapi import Depends, APIRouter, HTTPException
from models import Role, Application, AppUser
from sqlalchemy.orm import Session
from schemas.common import ResponseMessage
from security import decode_token, hashed
from pydantic import UUID4

route = APIRouter(prefix="/app_user", tags=["Usuários dos Apps"])


@route.get(
    "/{application_public_id}",
    response_model=CreateAppUserResponse | list[CreateAppUserResponse],
)
def get_app_user(
    application_public_id: UUID4,
    id: int = None,
    db: Session = Depends(get_db),
    token: dict = Depends(decode_token),
):

    has_application = (
        db.query(Application)
        .filter(
            Application.owner_id == token["id"],
            Application.public_id == application_public_id,
        )
        .first()
    )

    if not has_application:
        raise HTTPException(404, "Aplicação não encontrada")

    if id:
        has_app_user = (
            db.query(AppUser)
            .join(Application)
            .filter(
                Application.owner_id == token["id"],
                Application.public_id == application_public_id,
                AppUser.id == id,
            )
            .first()
        )

        if not has_app_user:
            raise HTTPException(400, "Usuário da aplicação não encontrado")

        return has_app_user

    return (
        db.query(AppUser)
        .join(Application)
        .filter(
            Application.owner_id == token["id"],
            Application.public_id == application_public_id,
        )
        .all()
    )


@route.post("/{application_public_id}", response_model=CreateAppUserResponse)
def create_app_user(
    app_user: CreateAppUserRequest,
    application_public_id: UUID4,
    db: Session = Depends(get_db),
    token: dict = Depends(decode_token),
):
    has_application = (
        db.query(Application)
        .filter(
            Application.owner_id == token["id"],
            Application.public_id == application_public_id,
        )
        .first()
    )

    if not has_application:
        raise HTTPException(404, "Aplicação não encontrada")

    has_app_user = (
        db.query(AppUser)
        .join(Application)
        .filter(
            Application.owner_id == token["id"],
            Application.public_id == application_public_id,
            AppUser.email == app_user.email,
        )
        .first()
    )

    if has_app_user:
        raise HTTPException(400, "Email em uso")

    new_app_user = AppUser(
        email=app_user.email,
        password=hashed(app_user.password),
        user_id=token["id"],
        application_id=has_application.id,
    )

    db.add(new_app_user)
    db.commit()
    db.refresh(new_app_user)
    return new_app_user


@route.put("/{application_public_id}", response_model=CreateAppUserResponse)
def update_app_user(
    application_public_id: UUID4,
    app_user: CreateAppUserResponse,
    db: Session = Depends(get_db),
    token: dict = Depends(decode_token),
):
    has_application = (
        db.query(Application)
        .filter(
            Application.owner_id == token["id"],
            Application.public_id == application_public_id,
        )
        .first()
    )

    if not has_application:
        raise HTTPException(404, "Aplicação não encontrada")

    has_app_user = (
        db.query(AppUser)
        .join(Application)
        .filter(
            Application.owner_id == token["id"],
            Application.public_id == application_public_id,
            AppUser.id == app_user.id,
        )
        .first()
    )

    if not has_app_user:
        raise HTTPException(400, "Usuário da aplicação não encontrado")

    if app_user.role_id:
        has_role = (
            db.query(Role)
            .join(Application)
            .filter(
                Application.owner_id == token["id"],
                Application.public_id == application_public_id,
                Role.id == app_user.role_id,
            )
            .first()
        )

        if not has_role:
            raise HTTPException(400, "Role não encontrada")

    can_use_email = (
        db.query(AppUser)
        .join(Application)
        .filter(
            Application.owner_id == token["id"],
            Application.public_id == application_public_id,
            AppUser.email == app_user.email,
        )
        .first()
    )

    if can_use_email.id != app_user.id:
        raise HTTPException(400, "Email em uso")

    has_app_user.email = app_user.email
    has_app_user.password = hashed(app_user.password)
    has_app_user.role_id = app_user.role_id

    db.commit()
    db.refresh(has_app_user)
    return has_app_user


@route.delete("/{application_public_id}")
def delete_user_app(
    id: int,
    application_public_id: UUID4,
    db: Session = Depends(get_db),
    token: dict = Depends(decode_token),
):
    has_application = (
        db.query(Application)
        .filter(
            Application.owner_id == token["id"],
            Application.public_id == application_public_id,
        )
        .first()
    )

    if not has_application:
        raise HTTPException(404, "Aplicação não encontrada")

    has_app_user = (
        db.query(AppUser)
        .join(Application)
        .filter(
            Application.owner_id == token["id"],
            Application.public_id == application_public_id,
            AppUser.id == id,
        )
        .first()
    )

    if not has_app_user:
        raise HTTPException(400, "Usuário da aplicação não encontrado")

    db.delete(has_app_user)
    db.commit()
    return ResponseMessage(message="Usuário da aplicação deletado com sucesso!")
