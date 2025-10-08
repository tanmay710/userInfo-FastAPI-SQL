from fastapi import FastAPI,HTTPException,Depends,status
from database.database import db_dependency
import models.personalInfo_model
from schemas.personalInfo.personalInfo_base import PersonalInfoBase
from schemas.personalInfo.personalInfo_update import PersonalInfoUpdate
import models.education_model


personalInfo_model = models.personalInfo_model
personalInfo_object = PersonalInfoBase
personalInfo_update_object = PersonalInfoUpdate

education_model = models.education_model

async def create_user_personalInfo(personalInfo : personalInfo_object,db : db_dependency):
    exist_pI = db.query(personalInfo_model.PersonalInfo).filter(personalInfo_model.PersonalInfo.userid == personalInfo.userid).first()
    if exist_pI :
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="Personal info already exists")
    db_personalInfo = personalInfo_model.PersonalInfo(**personalInfo.model_dump())
    db.add(db_personalInfo)
    db.commit()

async def view_personalInfo(user_id : int,db : db_dependency):
    personalInfo = db.query(personalInfo_model.PersonalInfo).filter(personalInfo_model.PersonalInfo.userid == user_id).first()
    if personalInfo is None :
        raise HTTPException(status_code=404,detail="personal info not found")
    return personalInfo

async def view_all_personalInfo(db : db_dependency):
    personalInfos = db.query(personalInfo_model.PersonalInfo).all()
    return personalInfos

async  def update_personalInfo(user_id : int,personalInfo_update : personalInfo_update_object,db : db_dependency):
    db_user_personal = db.query(personalInfo_model.PersonalInfo).filter(personalInfo_model.PersonalInfo.userid == user_id).first()
    if db_user_personal is None :
        raise HTTPException(status_code=404,detail="personal info not found")
    if (personalInfo_update.middlename != None and personalInfo_update.middlename != 'string'):
        db_user_personal.middlename = personalInfo_update.middlename # type: ignore
    if (personalInfo_update.jobTitle != None and personalInfo_update.jobTitle != 'string'):
        db_user_personal.jobTitle = personalInfo_update.jobTitle # type: ignore
    if (personalInfo_update.department != None and personalInfo_update.department != 'string'):
        db_user_personal.department = personalInfo_update.department # type: ignore
    db.commit()
    db.refresh(db_user_personal)

async def delete_personalInfo(user_id : int , db : db_dependency):
    db_personalInfo = db.query(personalInfo_model.PersonalInfo).filter(personalInfo_model.PersonalInfo.userid == user_id).first()
    personalInfo_id = db_personalInfo.personalInfoId   # type: ignore
    db_education = db.query(education_model.Education).filter(education_model.Education.personalInfoId == personalInfo_id).first()
    if db_personalInfo is None : 
        raise HTTPException(status_code=404,detail="personal info not found")
    db.delete(db_personalInfo)
    db.delete(db_education)
    db.commit()