from typing import List
from fastapi import FastAPI,HTTPException,Depends,status,APIRouter
from database.database import db_dependency
from repositories.degree_honors_repository import add_degree_honors,view_degree_honors
from schemas.degree_honors.view_degreeHonors import ViewDegreeHonors
from auth.auth import oauth2scheme

router = APIRouter(
    prefix = "/degree-honors",
    tags = ["degree-honors"],
    dependencies= [Depends(oauth2scheme)]
)

@router.post("/add")
async def post_degree_honors(degreeId : int, honorsId : int,db : db_dependency):
    return await add_degree_honors(degreeId,honorsId,db)

@router.get("/view-honors",status_code= status.HTTP_200_OK,response_model= List[ViewDegreeHonors])
async def view_honors(degreeId : int,db: db_dependency):
    return await view_degree_honors(degreeId,db)