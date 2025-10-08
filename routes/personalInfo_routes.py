from typing import List
from fastapi import FastAPI,HTTPException,Depends,status,APIRouter
from database.database import db_dependency
from repositories.personalInfo_repository import create_user_personalInfo,view_personalInfo,update_personalInfo,delete_personalInfo,view_all_personalInfo
import models.personalInfo_model
from schemas.personalInfo.personalInfo_base import PersonalInfoBase
from schemas.personalInfo.personalInfo_update import PersonalInfoUpdate
from schemas.personalInfo.personalInfo_view import PersonalInfoView
from auth.auth import oauth2scheme

personalInfo_model = models.personalInfo_model
personalInfo_object = PersonalInfoBase
personalInfo_update_object = PersonalInfoUpdate

router = APIRouter(
    prefix = "/personal-info",
    tags = ["personal-info"],
    dependencies= [Depends(oauth2scheme)]
)


@router.post("/",status_code=status.HTTP_201_CREATED)
async def postPersonalInfo(personalInfo : personalInfo_object,db : db_dependency):
    return await create_user_personalInfo(personalInfo,db)

@router.get("/view/{user_id}",status_code=status.HTTP_200_OK,response_model=PersonalInfoView)
async def get_personalInfo(user_id : int,db : db_dependency):
    return await view_personalInfo(user_id,db)

@router.get("/view-allpersonal",status_code= status.HTTP_200_OK,response_model= List[PersonalInfoView])
async def get_all_personalInfo(db : db_dependency):
    return await view_all_personalInfo(db)

@router.put("/update/{user_id}",status_code=status.HTTP_200_OK)
async def put_userInfo(user_id : int,personalInfo_update : personalInfo_update_object,db : db_dependency):
    return await update_personalInfo(user_id,personalInfo_update,db)

@router.delete("/delete/{user_id}",status_code=status.HTTP_200_OK)
async def remove_personalInfo(user_id : int , db : db_dependency):
    return await delete_personalInfo(user_id,db)

