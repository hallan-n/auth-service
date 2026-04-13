from datetime import datetime, timedelta
from fastapi import Header
import bcrypt
from jose import jwt
from fastapi import HTTPException
from consts import SECRET_KEY, ALGORITHM, EXPIRE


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


def decode_token(token: str = Header(...)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        if payload["type"] == "app_user":
            raise HTTPException(401, "Token inválido ou expirado!")

        return payload
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(401, "Token inválido ou expirado!")
