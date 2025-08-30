import datetime
from typing import Optional
from pydantic import  BaseModel, ConfigDict

class Post(BaseModel):
    title: str
    text: str

    model_config = ConfigDict(from_attributes=True)

class ExtraPost(Post):
    id : int
    created_at : datetime.datetime
    user_id : int

class ExtractPost(BaseModel):
    Posts : ExtraPost
    total_likes: int
    model_config = ConfigDict(from_attributes=True)


class Uservalid(BaseModel):
    username: str
    password: str
    real_name: str

class TokenData(BaseModel):
    id: Optional[str] = None

class Token(BaseModel):
    access_token: str
    token_type: str

class Like(BaseModel):
    post_id: int
    liked: bool #liked will be True, unliked will be False
