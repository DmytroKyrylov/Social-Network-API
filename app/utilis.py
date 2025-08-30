from passlib.context import CryptContext


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_pls(password:str):
    return pwd_context.hash(password)

def verify(users_password:str, db_password:str):
    return pwd_context.verify(users_password, db_password)