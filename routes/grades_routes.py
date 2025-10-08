from typing import List
from fastapi import APIRouter,status
from schemas.grades.grades_post import GradesPost
from schemas.grades.grades_view import GradesView
from database.database import db_dependency
from repositories.grades_repository import add_grade,view_grade,view_all_grades
router = APIRouter(
    prefix="",
    tags=["Grades"]
)

@router.post("/add-grades",status_code= status.HTTP_201_CREATED)
async def post_grades(grade : GradesPost,db : db_dependency):
    return await add_grade(grade,db)

@router.get("/view-grade",status_code=status.HTTP_200_OK,response_model= GradesView)
async def get_grades(grade_id : int, db : db_dependency):
    return await view_grade(grade_id,db)

@router.get("/view-all-grades",status_code= status.HTTP_200_OK,response_model= List[GradesView])
async def get_all_grades(db : db_dependency):
    return await view_all_grades(db)