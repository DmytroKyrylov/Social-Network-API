import jwt
from .database.session import get_db
from .database.models import *

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jwt.exceptions import InvalidTokenError
from datetime import  datetime, timedelta, timezone

from pydantic import ValidationError
from sqlalchemy.orm import Session

from .schemas import main_shema
from .schemas.config import settings

oauth2_schema = OAuth2PasswordBearer(tokenUrl="login")

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=settings.access_token_expire_minutes)
    to_encode.update({"exp": expire})

    encoded_jwt = jwt.encode(to_encode, settings.secret_key, algorithm=settings.algorithm)
    return encoded_jwt

def verify_access_token(token:str, credential_exception):
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms= [settings.algorithm])
        user_id :str = payload.get("user_id")

        if user_id is None:
            raise credential_exception

        token_data = main_shema.TokenData(id = str(user_id))

    except InvalidTokenError:
        raise credential_exception

    return token_data

def get_current_user(token: str = Depends(oauth2_schema), db: Session = Depends(get_db)):
    credential_exception = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                                         detail='Could not validate credentials',
                                         headers={"WWW-Authenticate":"Bearer"})

    token = verify_access_token(token, credential_exception)

    user_object = db.query(User).filter(User.id == token.id).first()

    return user_object