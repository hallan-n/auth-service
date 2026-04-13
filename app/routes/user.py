from database import get_db
from fastapi import Depends, APIRouter
from models import User
from sqlalchemy.orm import Session
from schemas.user import CreateUserRequest, CreateUserResponse, GetUserResponse
from security import hashed, get_current_owner

route = APIRouter(prefix="/user", tags=["Usuários"])


@route.post("", response_model=CreateUserResponse)
def create_user(user: CreateUserRequest, db: Session = Depends(get_db)):
    new_user = User(email=user.email, password=hashed(user.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@route.get("/me", response_model=GetUserResponse)
def get_me(db: Session = Depends(get_db), user: User = Depends(get_current_owner)):
    return db.query(User).filter(User.email == user.id).first()
