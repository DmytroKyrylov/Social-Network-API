from fastapi import APIRouter, HTTPException, status
from fastapi.params import Depends

from ..utilis import *
from ..schemas.main_shema import *
from  ..database.session import *
from  ..database.models import *

users = APIRouter(prefix='/users', tags=["USERS"])

@users.post('/')
def create_user(user_data: Uservalid, db: Session = Depends(get_db)):
    user_check = db.query(User).filter(user_data.username == User.username).first()
    if user_check:
        raise HTTPException(status_code= status.HTTP_400_BAD_REQUEST,
                            detail= f"User with {user_data.username} already exists")
    password = hash_pls(user_data.password)
    user = User(username = user_data.username, password = password, real_name = user_data.real_name)
    db.add(user)
    db.commit()
    return  {'status': f"user {user_data.username} created successfully"}

@users.get("/")
def get_user (db: Session = Depends(get_db)):
    all_users = db.query(User).all()
    return {"all_users": all_users}