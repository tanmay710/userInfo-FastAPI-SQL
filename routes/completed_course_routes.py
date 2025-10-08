from typing import List
from fastapi import APIRouter,status
from database.database import db_dependency
from schemas.completed_course.completed_course_post import CompletedCoursePost
from schemas.completed_course.completed_course_update import CompletedCourseUpdate
from repositories.completedCourse_repository import addCompletedCourse,viewCompletedCourse,viewAllCompletedCourse,updateCompletedCourse,deleteCompletedCourse
router = APIRouter(
    prefix= "",
    tags= ["completedCourse"]
)

@router.post("/{user_courseId}/add-completedCourse",status_code= status.HTTP_201_CREATED)
async def post_completedCourse(user_courseId : int,course : List[CompletedCoursePost],db : db_dependency):
    return await addCompletedCourse(user_courseId,course,db)

@router.get("/view-completedCourse",status_code=status.HTTP_200_OK)
async def get_completed_course(course_id : int,db : db_dependency):
    return await viewCompletedCourse(course_id,db)

@router.get("/view-all-completedCourse",status_code= status.HTTP_200_OK)
async def get_all_completed_course(userCourseId : int, db : db_dependency):
    return await viewAllCompletedCourse(userCourseId,db)

@router.put("/update-completedCourse/{completedCourseId}",status_code= status.HTTP_200_OK)
async def put_completedCourse(completedCourseId : int,CompletedCourse : CompletedCourseUpdate,db : db_dependency):
    return await updateCompletedCourse(completedCourseId,CompletedCourse,db)

@router.delete("/delete-completedCourse",status_code= status.HTTP_200_OK)
async def removeCompletedCourses(userCourseId : int, db : db_dependency):
    return await deleteCompletedCourse(userCourseId,db)