from typing import List
from fastapi import FastAPI,HTTPException,Depends,status,APIRouter
from database.database import db_dependency
import models.degree_model
from schemas.degree import degree_post,degree_view
import models.education_model
from repositories.degree_repository import create_degree,view_all_degrees,view_degree
from auth.auth import oauth2scheme

degree_model = models.degree_model
degree_post_object = degree_post.DegreePost
degree_view = degree_view.DegreeView
education_model = models.education_model

router = APIRouter(
    prefix = "/degree",
    tags = ["degree"],
    dependencies= [Depends(oauth2scheme)]
)

@router.post("/post-degree",status_code = status.HTTP_201_CREATED)
async def post_degree(education_id : int,degree_post : degree_post_object,db : db_dependency):
    return await create_degree(education_id,degree_post,db)

@router.get("/user/{education_id}/view-degrees",status_code = status.HTTP_200_OK,response_model=List[degree_view])
async def get_user_all_degrees(education_id : int,db : db_dependency):
    return await view_all_degrees(education_id,db)

@router.get("/user/view-degree/{degree_id}",status_code = status.HTTP_200_OK,response_model= degree_view)
async def view_single_degree(degree_id : int , db : db_dependency):
    return await view_degree(degree_id,db)