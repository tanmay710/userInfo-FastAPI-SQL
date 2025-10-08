from fastapi import FastAPI,HTTPException,Depends,status,APIRouter
from database.database import db_dependency
from repositories.user_repository import create_user,view_user,update_user,delete_user,user_login,view_all_user,update_password,usernameView
from models import user_model
from schemas.user.user_base import UserBase
from schemas.user.user_update import UserUpdate
from schemas.user.user_view import UserView
from schemas.user.user_password_update import UserPasswordUpdate
from typing import Annotated, List
from auth.auth import get_current_user,oauth2scheme
from fastapi.security import OAuth2PasswordRequestForm

User = user_model.User
user_object = UserBase
user_update_object = UserUpdate

router = APIRouter(
    prefix = "/user",
    tags = ["user"],   
)

user_router = APIRouter(
    prefix= "/user",
    tags= ["view"],
    dependencies= [Depends(oauth2scheme)]
)

@router.post("/register/",status_code=status.HTTP_201_CREATED)
async def post_user(user : user_object,db : db_dependency):
    return await create_user(user,db)

@router.post("/login",status_code= status.HTTP_200_OK)
async def post_login(form_data : Annotated[OAuth2PasswordRequestForm,Depends()],db : db_dependency):
    return await user_login(form_data,db)

@router.get("/view",status_code=status.HTTP_200_OK,response_model=UserView)
async def get_user(user_id : int,db: db_dependency,currentUser : Annotated[UserBase,Depends(get_current_user)]):    
    return await view_user(user_id,db)
    
@router.get("/username")
async def usernameGet(username : str, db : db_dependency):
    return await usernameView(username,db)

@router.get("/view-all-user",status_code= status.HTTP_200_OK,response_model= List[UserView])
async def get_all_user(db : db_dependency):
    return await view_all_user(db)

@user_router.put("/update/{user_id}",status_code=status.HTTP_200_OK)
async def put_user(user_id : int,user_update : user_update_object,db : db_dependency):
    return await update_user(user_id,user_update,db)

@user_router.put("/change-password/{user_id}",status_code= status.HTTP_200_OK)
async def put_userPassword(user_id : int,passkey : UserPasswordUpdate,db : db_dependency):
    return await update_password(user_id,passkey,db)

@user_router.delete("/delete/{user_id}",status_code= status.HTTP_200_OK)
async def remove_user(user_id : int,db : db_dependency):
    return await delete_user(user_id,db)