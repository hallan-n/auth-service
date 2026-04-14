from database import get_db
from fastapi import Depends, APIRouter, HTTPException
from models import User
from sqlalchemy.orm import Session
from schemas.user import CreateUserRequest, CreateUserResponse, GetUserResponse
from security import hashed, get_current_owner

route = APIRouter(prefix="/user", tags=["Usuários"])


@route.post("", response_model=CreateUserResponse)
def create_user(user: CreateUserRequest, db: Session = Depends(get_db)):
    has_user = db.query(User).filter(User.email == user.email).first()
    if has_user:
        raise HTTPException(403, "Email não disponível")

    new_user = User(email=user.email, password=hashed(user.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@route.get("/me", response_model=GetUserResponse)
def get_me(user: User = Depends(get_current_owner)):
    return user
