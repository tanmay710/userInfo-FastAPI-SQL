from typing import List
from fastapi import FastAPI,HTTPException,Depends,status,APIRouter
from database.database import db_dependency
from repositories.honors_repository import createHonors,viewAllHonors
from schemas.honors.honors_base import HonorsBase
from schemas.honors.honors_view import HonorsView
honors_base_object = HonorsBase

router = APIRouter(
    prefix = "/honors",
    tags = ["honors"]
)

@router.post("/")
async def post_router(honor : honors_base_object,db : db_dependency):
    return await createHonors(honor,db)

@router.get("/view-all-honors", status_code= status.HTTP_200_OK,response_model= List[HonorsView])
async def getAllHonors(db : db_dependency):
    return await viewAllHonors(db)