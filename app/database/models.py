import datetime

from sqlalchemy import Column, Text, Integer, ForeignKey, DateTime
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Posts(Base):
    __tablename__ = 'posts'

    id = Column(Integer, primary_key = True)
    title = Column(Text)
    text = Column(Text)
    created_at = Column(DateTime, default=datetime.datetime.now(datetime.UTC))
    user_id = Column(Integer,
                     ForeignKey("users.id", ondelete="CASCADE"),
                     nullable=False)

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    username = Column(Text)
    password = Column(Text)
    real_name = Column(Text, nullable = True, default= "No name")

class Likes(Base):
    __tablename__ = 'likes'

    user_id = Column(Integer, ForeignKey("users.id"), primary_key=True)
    post_id = Column(Integer, ForeignKey("posts.id"), primary_key=True)