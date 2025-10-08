from typing import List
from fastapi import status,APIRouter
from database.database import db_dependency
from schemas.course_list.course_list_post import CourseListPost
from schemas.course_list.course_list_view import CourseListView
from repositories.courseList_repository import add_course,view_all_courses

router = APIRouter(
    prefix= "",
    tags= ["courseList"]
)

@router.post("/add-course",status_code= status.HTTP_201_CREATED)
async def post_course(course : CourseListPost,db : db_dependency):
    return await add_course(course,db)

@router.get("/view-all-courses",status_code= status.HTTP_200_OK,response_model= List[CourseListView])
async def view_courses(db : db_dependency):
    return await view_all_courses(db)