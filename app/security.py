from datetime import datetime, timedelta
from fastapi import Header
import bcrypt
from jose import jwt
from fastapi import HTTPException
from consts import SECRET_KEY, ALGORITHM, EXPIRE
from fastapi import Depends
from sqlalchemy.orm import Session
from database import get_db
from models import User, AppUser


def hashed(password: str):
    salt = bcrypt.gensalt()
    hash = bcrypt.hashpw(password.encode("utf-8"), salt)
    return hash.decode("utf-8")


def check_hash(hashed: str, password: str):
    return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))


def create_access_token(data: dict, expires_delta: timedelta = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=EXPIRE)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def _decode_token(token: str = Header(...)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(401, "Token inválido ou expirado!")


def _get_current_user(
    payload: dict = Depends(_decode_token), db: Session = Depends(get_db)
):
    user_id = payload.get("sub")

    if not user_id:
        raise HTTPException(401, "Token inválido")

    if payload.get("type") == "owner":
        user = db.query(User).filter(User.id == int(user_id)).first()
        if not user:
            raise HTTPException(401, "Usuário não encontrado")

        return {"type": "owner", "user": user}

    if payload.get("type") == "app_user":
        user = (
            db.query(AppUser).filter(AppUser.id == int(user_id.split(":")[-1])).first()
        )

        if not user:
            raise HTTPException(401, "Usuário do app inválido")

        return {
            "type": "app_user",
            "user": user,
        }

    raise HTTPException(401, "Tipo de token inválido")


def get_current_owner(user_data=Depends(_get_current_user)):
    if user_data["type"] != "owner":
        raise HTTPException(403, "Rota restrita")
    return user_data["user"]


def get_current_app_user(user_data=Depends(_get_current_user)):
    if user_data["type"] not in ["owner", "app_user"]:
        raise HTTPException(403, "Rota restrita")
    return user_data["user"]
