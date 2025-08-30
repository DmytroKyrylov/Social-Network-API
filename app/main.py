from fastapi import FastAPI, Response, status, Depends, Body
from pydantic import BaseModel
from sqlalchemy.orm import Session
from .routers import post, login, user, like_system
from .schemas import main_shema
from .database.alchemy_engine import engine
from .database.models import Base
from .database.session import get_db




app = FastAPI()

# Base.metadata.create_all(engine)

app.include_router(post.posts)
app.include_router(login.login_router)
app.include_router(user.users)
app.include_router(like_system.like_router)