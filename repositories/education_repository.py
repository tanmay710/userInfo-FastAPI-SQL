from fastapi import FastAPI,HTTPException,Depends,status
from database.database import db_dependency
import models.education_model
import models.personalInfo_model
from schemas.personalInfo.personalInfo_base import PersonalInfoBase
from schemas.personalInfo.personalInfo_update import PersonalInfoUpdate

personalInfo_model = models.personalInfo_model
personalInfo_object = PersonalInfoBase
personalInfo_update_object = PersonalInfoUpdate

education_model = models.education_model

async def create_education(personalInfo_Id : int, db : db_dependency):
    personalInfo = db.query(personalInfo_model.PersonalInfo).filter(personalInfo_model.PersonalInfo.personalInfoId == personalInfo_Id).first()
    if personalInfo is None:
        raise HTTPException(status_code=404,detail="personal info not found")
    educationInfo = db.query(education_model.Education).filter(education_model.Education.personalInfoId == personalInfo_Id).first()
    if educationInfo :
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="education already exists")
    db_education = education_model.Education(
        personalInfoId = personalInfo_Id
    )
    

    db.add(db_education)
    db.commit()