from datetime import timedelta,datetime, timezone
from typing import Annotated
from fastapi import APIRouter,Depends,HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from starlette import status
from database.database import SessionLocal,db_dependency
from models.user_model import User
from fastapi.security import OAuth2PasswordRequestForm,OAuth2PasswordBearer
from jose import jwt,JWTError
from passlib.context import CryptContext
from jose import JWTError,jwt


SECRET_KEY = '6e56e6a7abb8c750ee08fe6a0b1ebe0a13893ad5c5a4da15f95c54aa2e18be53'
ALGORITHM = 'HS256'
ACCESS_TOKEN_EXPIRE_MINUTES = 30

bcrypt_context = CryptContext(schemes =["bcrypt"],deprecated= "auto")
oauth2scheme = OAuth2PasswordBearer(tokenUrl="user/login")

def generate_password(password):
    return bcrypt_context.hash(password)

def verify_password(plain_password,hashed_password):
    return bcrypt_context.verify(plain_password,hashed_password)

def create_access_token(data : dict,expires_delta : timedelta | None = None):
    to_encode = data.copy()
    if expires_delta : 
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=15)
    to_encode.update({"exp" : expire})
    encoded_jwt = jwt.encode(to_encode,SECRET_KEY,algorithm= ALGORITHM)
    return encoded_jwt

async def get_current_user(token : Annotated[str,Depends(oauth2scheme)],db : db_dependency ):

    credential_exception = HTTPException(status_code= status.HTTP_401_UNAUTHORIZED,
                                         detail="Could not validate credential",
                                         headers={"WWW.Authenticate": "Bearer"})
    try :
        payload = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        username = payload.get("sub")
        if username is None :
            raise credential_exception
    except JWTError :
        raise credential_exception
    user = db.query(User).filter(User.username == username).first()
    if user is None :
        raise credential_exception
    return user
