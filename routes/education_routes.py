from fastapi import FastAPI,HTTPException,Depends,status,APIRouter
from database.database import db_dependency
from repositories.education_repository import create_education
from auth.auth import oauth2scheme
router = APIRouter(
    prefix = "/education",
    tags = ["education"],
    dependencies= [Depends(oauth2scheme)]
)

@router.post("/",status_code = status.HTTP_201_CREATED)
async def post_education(personalInfo_Id : int, db : db_dependency):
    return await create_education(personalInfo_Id,db)
