from sqlalchemy.orm import Session
from .alchemy_engine import engine


def get_db():
    db = Session(bind=engine,  autocommit=False, autoflush=False)
    try:
        yield db
    finally:
        db.close()