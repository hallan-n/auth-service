from database import get_db
from fastapi import Depends, APIRouter, HTTPException
from models import User
from sqlalchemy.orm import Session
from schemas.user import CreateUserRequest
from security import check_hash, create_access_token

route = APIRouter(prefix="/auth", tags=["Usuários"])


@route.post("")
def login(login: CreateUserRequest, db: Session = Depends(get_db)):
    has_user = db.query(User).filter(User.email == login.email).first()
    if not has_user:
        raise HTTPException(404, "Login não encontrado.")

    if not check_hash(has_user.password, login.password):
        raise HTTPException(404, "Credenciais incorretas.")

    data = {"sub": has_user.email, "id": has_user.id}
    access_token = create_access_token(data)
    return {"access_token": access_token, "token_type": "bearer"}
