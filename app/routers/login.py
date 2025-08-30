from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security.oauth2 import  OAuth2PasswordRequestForm
from ..schemas.main_shema import Uservalid
from ..database.models import *
from ..database.session import *
from ..utilis import *
from ..oauth import *


login_router = APIRouter(prefix='/login', tags=["LOGIN"])

@login_router.post("/")
def login_registration(user_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == user_data.username).first()

    if not user:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Invalid Credentials")

    if not verify(user_data.password, user.password):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Invalid Credentials")

    access_token = create_access_token({"user_id":user.id})
    return {'access_token':access_token, "token_type": "bearer"}
