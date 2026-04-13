from database import get_db
from fastapi import Depends, APIRouter, HTTPException
from models import Application
from sqlalchemy.orm import Session
from schemas.application import (
    CreateApplicationRequest,
    CreateApplicationResponse,
    GetApplicationResponse,
    PutApplicationRequest,
    PutApplicationResponse,
)
from schemas.common import ResponseMessage
from security import decode_token
from pydantic import UUID4

route = APIRouter(prefix="/applicantion", tags=["Aplicações"])


@route.get("", response_model=GetApplicationResponse | list[GetApplicationResponse])
def get_application(
    public_id: UUID4 = None,
    db: Session = Depends(get_db),
    token: dict = Depends(decode_token),
):
    if public_id:
        return (
            db.query(Application)
            .filter(
                Application.public_id == public_id, Application.owner_id == token["sub"]
            )
            .first()
        )

    return db.query(Application).filter(Application.owner_id == token["sub"]).all()


@route.post("", response_model=CreateApplicationResponse)
def create_application(
    application: CreateApplicationRequest,
    db: Session = Depends(get_db),
    token: dict = Depends(decode_token),
):
    new_application = Application(name=application.name, owner_id=token["sub"])
    db.add(new_application)
    db.commit()
    db.refresh(new_application)
    return new_application


@route.put("", response_model=PutApplicationResponse)
def update_application(
    application: PutApplicationRequest,
    db: Session = Depends(get_db),
    token: dict = Depends(decode_token),
):
    has_application = (
        db.query(Application)
        .filter(
            Application.public_id == application.public_id,
            Application.owner_id == token["sub"],
        )
        .first()
    )

    if not has_application:
        raise HTTPException(status_code=404, detail="Aplicação não encontrada")

    has_application.name = application.name

    db.commit()
    db.refresh(has_application)
    return has_application


@route.delete("", response_model=ResponseMessage)
def delete_application(
    public_id: UUID4, db: Session = Depends(get_db), token: dict = Depends(decode_token)
):
    has_application = (
        db.query(Application)
        .filter(
            Application.public_id == public_id, Application.owner_id == token["sub"]
        )
        .first()
    )

    if not has_application:
        raise HTTPException(status_code=404, detail="Aplicação não encontrada")

    db.delete(has_application)
    db.commit()

    return ResponseMessage(message="Aplicação deletada com sucesso!")
