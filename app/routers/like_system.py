from fastapi import APIRouter, status, Response, Depends
from sqlalchemy.orm import Session

from ..schemas import main_shema
from ..database.models import *
from ..database.session import get_db
from ..oauth import *

like_router = APIRouter(prefix="/like", tags=['Like System'])

@like_router.post("/")
def like_a_post(like_data: main_shema.Like, db: Session = Depends(get_db), user_obj: User = Depends(get_current_user), response = Response()):
    post_exists = db.query(Posts).filter(like_data.post_id == Posts.id).first()
    if not post_exists:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail= f"Post with id: {like_data.post_id} doesn't exist")

    is_liked = db.query(Likes).filter(user_obj.id == Likes.user_id, like_data.post_id == Likes.post_id).first()
    if is_liked:
        db.delete(is_liked)
        db.commit()
        response.status_code = status.HTTP_205_RESET_CONTENT
        return {"status": f"like from user {user_obj.id} "
                      f"on post with id:{like_data.post_id} "
                      f"has been removed"}

    new_like = Likes(user_id = user_obj.id, post_id = like_data.post_id)
    db.add(new_like)
    db.commit()
    response.status_code = status.HTTP_201_CREATED
    return {"status": f"like from user {user_obj.id} "
                      f"on post with id:{like_data.post_id} "
                      f"has been created successfully"}

