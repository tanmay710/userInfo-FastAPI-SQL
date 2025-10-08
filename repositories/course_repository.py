from database.database import db_dependency
from schemas.course import course_base,course_update
from models.course_model import Course
from models.degree_model import Degrees
from fastapi import FastAPI,HTTPException,Depends,status

course_object = course_base.CourseBase
course_update_object = course_update.CourseUpdate

async def add_course(course : course_object,db : db_dependency):
    db_course = db.query(Course).filter(Course.degreeId == course.degreeId).first()
    db_degree = db.query(Degrees).filter(Degrees.degreeId == course.degreeId).first()
    if db_degree is None :
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND,detail="Degree doesnt exist")
    if db_course :
        raise HTTPException(status_code= status.HTTP_409_CONFLICT,detail="course for this degree already exists")
    add_course = Course(**course.model_dump())
    db_degree.credits = course.totalCredits # type: ignore
    db.add(add_course)
    db.commit()
    db.refresh(db_degree)
  
async def view_course(userCourse_Id : int,db : db_dependency):
    course = db.query(Course).filter(Course.user_courseId == userCourse_Id).first()
    if course is None :
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND,detail="No such course exists")
    return course

async def update_course(degree_id : int, db : db_dependency,course : course_update_object):
    db_course = db.query(Course).filter(Course.degreeId == degree_id).first()
    db_degree = db.query(Degrees).filter(Degrees.degreeId == degree_id).first()
    if db_degree is None :
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND,detail="Degree doesnt exist")
    if db_course is None :
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND,detail="Course not found")
    if course.totalCredits != None:
        db_course.totalCredits = course.totalCredits # type: ignore
    if course.electiveCredits != None:
        db_course.electiveCredits = course.electiveCredits # type: ignore
    if course.minorCredits != None:
        db_course.minorCredits = course.minorCredits # type: ignore
    if course.majorCredits != None :
        db_course.majorCredits = course.majorCredits # type: ignore
    db.commit()
    db.refresh(db_course)
    db_degree.credits = course.totalCredits # type: ignore
    db.commit()
    db.refresh(db_degree)
    
async def delete_course(degree_Id : int,db : db_dependency):
    course = db.query(Course).filter(Course.degreeId == degree_Id).first()
    if course is None :
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND,detail="Course not found")
    db.delete(course)
    db.commit()