from sqlalchemy import create_engine
from ..schemas.config import settings

engine = create_engine(f"postgresql://{settings.database_user_name}"
                       f":@{settings.database_host}:{settings.database_port}"
                       f"/{settings.database_name}")