from fastapi import FastAPI,HTTPException,Depends,status,APIRouter
from database.database import db_dependency
from auth.auth import oauth2scheme
from schemas.course import course_base,course_update,course_view

from repositories.course_repository import add_course,view_course,update_course,delete_course
course_object = course_base.CourseBase

router = APIRouter(
    prefix= "",
    tags= ["course"],
    dependencies= [Depends(oauth2scheme)]
)

@router.post("/add-user-course",status_code=status.HTTP_201_CREATED)
async def post_course(course : course_object,db : db_dependency):
    return await add_course(course,db)

@router.get("/view-course",status_code= status.HTTP_200_OK,response_model= course_view.CourseView)
async def get_course(course_id : int, db : db_dependency):
    return await view_course(course_id,db)

@router.put("/update-course",status_code= status.HTTP_200_OK)
async def put_course(degree_id : int,course : course_update.CourseUpdate,db : db_dependency):
    return await update_course(degree_id,db,course)

@router.delete("/delete-course",status_code=status.HTTP_200_OK)
async def remove_course(degreeId : int,db : db_dependency):
    return await delete_course(degreeId,db)