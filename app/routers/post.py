from fastapi import APIRouter, status, Response, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Optional

from ..schemas import main_shema
from ..database.models import *
from ..database.session import get_db
from ..oauth import *

posts = APIRouter(prefix='/posts', tags=["POSTS"])

@posts.get('/', response_model= List[main_shema.ExtractPost])
def index( db: Session = Depends(get_db), limit:int = 10, search: Optional[str] = '', skip:int = 0):
    # all_posts = db.query(Posts).all()
    all_posts_with_likes = (db.query(Posts, func.count(Likes.user_id).label("total_likes"))
                            .join(Likes, Posts.id == Likes.post_id, isouter=True)
                            .filter(Posts.title.contains(search))
                            .group_by(Posts.id)
                            .limit(limit)
                            .offset(skip)
                            .all())

    return all_posts_with_likes

@posts.post('/', status_code=status.HTTP_201_CREATED)
def index(data: main_shema.Post, db: Session = Depends(get_db), user_obj: User = Depends(get_current_user)):

    info_to_save = Posts(title = data.title, text = data.text, user_id = user_obj.id )
    db.add(info_to_save)
    db.commit()

    return {"response":"post created"}

@posts.get("/{post_id}", response_model= main_shema.ExtractPost)
def get_post_by_id(post_id:int , db: Session = Depends(get_db)):

    requested_post = (db.query(Posts, func.count(Likes.user_id).label("total_likes"))
                            .join(Likes, Posts.id == Likes.post_id, isouter=True)
                            .filter(Posts.id == post_id)
                            .group_by(Posts.id)
                            .first())

    if requested_post is None:
        return {"No post with id:": f"{post_id}"}

    return requested_post

@posts.delete('/{item_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_post(item_id: int,  response: Response, db: Session = Depends(get_db), current_user = Depends(get_current_user)):

    item = db.query(Posts).filter(Posts.id == item_id).first()

    if item is not None:

        try:
            if current_user.id != item.user_id:
                raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                                    detail="Not authorised to perform requested action")
        except:
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                                detail="Probably item.user_id doesnt exist, check db models")
        db.delete(item)
        db.commit()
    else:
        response.status_code=status.HTTP_400_BAD_REQUEST
        return {"data":"User doesn't exist"}

    return {"response":f"post with id: {item_id}, has been deleted"}


@posts.delete('/', status_code=status.HTTP_200_OK)
def delete_posts(db: Session = Depends(get_db), user_id: int = Depends(get_current_user)):
    items = db.query(Posts).all()
    for each in items:
        db.delete(each)
    db.commit()
    return {"response":"all posts deleted"}
