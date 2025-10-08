from typing import List
from fastapi import APIRouter,HTTPException,status
from schemas.professor.professor_base import ProfessorBase
from schemas.professor.professor_view import ProfessorView
from database.database import db_dependency
from repositories.professor_repository import add_professor,view_professor,view_all_professors
router = APIRouter(
    prefix= "",
    tags= ["professor"]
)

@router.post("/add-professor",status_code= status.HTTP_201_CREATED)
async def post_professor(professor : ProfessorBase, db :db_dependency):
    return await add_professor(professor,db)

@router.get("/view-professor",status_code= status.HTTP_200_OK, response_model=ProfessorView)
async def get_professor(professor_id : int,db : db_dependency):
    return await view_professor(professor_id,db)

@router.get("/view-all-professors",status_code= status.HTTP_200_OK,response_model= List[ProfessorView])
async def get_all_professors(db : db_dependency):
    return await view_all_professors(db)