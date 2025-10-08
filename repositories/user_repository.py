from typing_extensions import Annotated, Doc
from fastapi import FastAPI,HTTPException,Depends,status
from database.database import db_dependency
import models.user_model
from schemas.user.user_base import UserBase
from schemas.user.user_update import UserUpdate
from schemas.user.user_password_update import UserPasswordUpdate
from auth.auth import generate_password,verify_password,ACCESS_TOKEN_EXPIRE_MINUTES,create_access_token,get_current_user
from typing import Annotated, Dict
from datetime import timedelta
from fastapi.security import OAuth2PasswordRequestForm
from custom_exceptions.unique_constraint_exception import UniqueConstraintViolation
user_model = models.user_model
user_object = UserBase
user_update_object = UserUpdate

async def create_user(user : user_object,db : db_dependency):
    db_user1 = db.query(user_model.User).filter(user_model.User.username == user.username).first()
    db_user2 = db.query(user_model.User).filter(user_model.User.email == user.email).first()
    violated_constraints = []
    if db_user1 :
        violated_constraints.append(f"Username '{user.username}' already exists")
    if db_user2 :
        violated_constraints.append(f"Email '{user.email}' already exists")
    if violated_constraints:
        raise UniqueConstraintViolation(details=violated_constraints)
    hashed_password = generate_password(user.password)
    db_user = user_model.User(
        firstname = user.firstname,
        lastname = user.lastname,
        email = user.email,
        username = user.username,
        password = hashed_password,
    )
    db.add(db_user)
    db.commit() 

async def usernameView(username : str, db : db_dependency):
    db_user = db.query(user_model.User).filter(user_model.User.username == username).first()
    if db_user is None :
        raise HTTPException(status_code=404,detail="user not found")
    return db_user

async def user_login(form_data : Annotated[OAuth2PasswordRequestForm,Depends()],db : db_dependency):
    credential_exception = HTTPException(status_code= status.HTTP_401_UNAUTHORIZED,
                                         detail="Could not validate credential",
                                         headers={"WWW.Authenticate": "Bearer"})
    user = db.query(user_model.User).filter(user_model.User.username == form_data.username).first()
    if not user or not verify_password(form_data.password,user.password):
        raise credential_exception
    access_token_expires = timedelta(minutes= ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data = {"sub" : user.username},
        expires_delta= access_token_expires
    )
    return {"access token" : access_token, "token_type" : "bearer"}

async def view_user(user_id : int,db: db_dependency):
    user = db.query(user_model.User).filter(user_model.User.userid == user_id).first()
    if user is None :
         raise HTTPException(status_code=404,detail="user not found")
    return user

async def view_all_user(db : db_dependency):
    users = db.query(user_model.User).all()
    return users

async def update_user(user_id : int,user_update : user_update_object,db : db_dependency):
    db_user = db.query(user_model.User).filter(user_model.User.userid == user_id).first()
    if db_user is None :
        raise HTTPException(status_code=404,detail="user not found")
    if (user_update.firstname != None and user_update.firstname != 'string'):
        db_user.firstname = user_update.firstname  # type: ignore
    if(user_update.lastname != None and user_update.lastname != 'string'):
        db_user.lastname = user_update.lastname  # type: ignore
    if(user_update.email != None and user_update.email != 'user@example.com' ):
        db_user.email = user_update.email  # type: ignore
    db.commit()
    db.refresh(db_user)

async def update_password(user_id : int,passwordUpdate : UserPasswordUpdate,db : db_dependency):
    credential_exception = HTTPException(status_code= status.HTTP_401_UNAUTHORIZED,
                                         detail="password does not match",
                                         headers={"WWW.Authenticate": "Bearer"})
    db_user = db.query(user_model.User).filter(user_model.User.userid == user_id).first()
    if db_user is None :
        raise HTTPException(status_code=404,detail="user not found")
    if not verify_password(passwordUpdate.previousPassword,db_user.password):
        raise credential_exception
    hashed_password = generate_password(passwordUpdate.password)
    db_user.password = hashed_password # type: ignore
    db.commit()
    db.refresh(db_user)

async def delete_user(user_id : int,db : db_dependency):
    db_user = db.query(user_model.User).filter(user_model.User.userid == user_id).first()
    if db_user is None :
        raise HTTPException(status_code=404,detail="user not found")
    db.delete(db_user)
    db.commit()