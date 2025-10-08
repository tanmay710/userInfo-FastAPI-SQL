from fastapi import HTTPException,status
from database.database import db_dependency
from models.courseList_model import CourseList
from schemas.course_list.course_list_post import CourseListPost

async def add_course(course : CourseListPost,db : db_dependency):
    db_course = CourseList(**course.model_dump())
    db.add(db_course)
    db.commit()

async def view_all_courses(db : db_dependency):
    courses = db.query(CourseList).all()
    return courses