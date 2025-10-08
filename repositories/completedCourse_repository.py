from typing import List
from database.database import db_dependency
from fastapi import HTTPException,status
from schemas.completed_course.completed_course_post import CompletedCoursePost
from schemas.completed_course.completed_course_update import CompletedCourseUpdate
from models.completed_course_model import CompletedCourse
from models.course_model import Course
from models.courseList_model import CourseList
from models.grades_model import Grades
from models.degree_model import Degrees
from services.gpa_calculator import gpa_calculator


async def addCompletedCourse(user_courseId : int,course : List[CompletedCoursePost], db : db_dependency):
    course_credits = []
    grade_points = []
    degreeId : int
    for courseItem in course :
        user_course = db.query(Course).filter(Course.user_courseId == courseItem.user_courseId).first()
        degreeId = user_course.degreeId # type: ignore
        courseListItem = db.query(CourseList).filter(CourseList.courseListId == courseItem.courseListId).first()
        grade = db.query(Grades).filter(Grades.gradeId == courseItem.gradeId).first()
        if user_courseId != courseItem.user_courseId:
            raise HTTPException(status_code= status.HTTP_400_BAD_REQUEST,detail="user course mismatch")
        if user_course is None :
            raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail= "User course not found")
        if courseListItem is None :
            raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail= "Course not found in course list")
        if grade is None :
            raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail= "Grade not found")
        gradePoint = courseListItem.course_credits * grade.quality_point
        course_credits.append(courseListItem.course_credits)
        grade_points.append(gradePoint)
        db_course = CompletedCourse(**courseItem.model_dump())
        db.add(db_course)
        db.commit()
    gpa = await gpa_calculator(course_credits,grade_points)
    degree = db.query(Degrees).filter(Degrees.degreeId == degreeId).first() # type: ignore
    degree.gpa = gpa  # type: ignore
    db.commit()
    db.refresh(degree)


async def viewCompletedCourse(completedCourse_id : int,db : db_dependency):
    course = db.query(CompletedCourse).filter(CompletedCourse.completed_courseId == completedCourse_id).first()
    if course is None :
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail= "Completed course not found")
    return course

async def viewAllCompletedCourse(user_courseId : int, db : db_dependency):
    courses = db.query(CompletedCourse).filter(CompletedCourse.user_courseId == user_courseId).all()
    if courses is None :
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail= "Completed course not found")
    return courses

async def updateCompletedCourse(completedCourseId : int,updateCourse : CompletedCourseUpdate ,db : db_dependency):
    db_completedCourse = db.query(CompletedCourse).filter(CompletedCourse.completed_courseId == completedCourseId).first()
    if db_completedCourse is None :
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail= "Completed course not found")
    db_userCourse = db.query(Course).filter(Course.user_courseId == db_completedCourse.user_courseId).first()
    db_degree = db.query(Degrees).filter(Degrees.degreeId == db_userCourse.degreeId).first() # type: ignore
    db_completedCourse.courseListId = updateCourse.courseListId # type: ignore
    db_completedCourse.gradeId = updateCourse.gradeId # type: ignore
    db_completedCourse.description = updateCourse.description # type: ignore
    db_completedCourse.sem = updateCourse.sem # type: ignore
    db.commit()
    db.refresh(db_completedCourse)
    db_allCompleteCourses = db.query(CompletedCourse).filter(CompletedCourse.user_courseId == db_completedCourse.user_courseId).all()
    course_credits = []
    grade_points = []
    for courses in db_allCompleteCourses:
        courseList = db.query(CourseList).filter(CourseList.courseListId ==db_completedCourse.courseListId).first()
        grade  = db.query(Grades).filter(Grades.gradeId == db_completedCourse.gradeId).first()
        if courseList and grade :
            gradePoint = courseList.course_credits * grade.quality_point
            course_credits.append(courseList.course_credits)
            grade_points.append(gradePoint)
    gpa = await gpa_calculator(course_credits,grade_points)
    db_degree.gpa = gpa # type: ignore
    db.commit()
    db.refresh(db_degree)

async def deleteCompletedCourse(userCourse_id : int,db : db_dependency):
    db_CompletedCourses = db.query(CompletedCourse).filter(CompletedCourse.user_courseId == userCourse_id).all()
    db_userCourse = db.query(Course).filter(Course.user_courseId == userCourse_id).first()
    db_degree = db.query(Degrees).filter(Degrees.degreeId == db_userCourse.degreeId).first() # type: ignore
    
    if db_CompletedCourses is None : 
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail= "Completed course not found")
    for courses in db_CompletedCourses:
        db.delete(courses)
        db.commit()
    db_degree.gpa = None # type: ignore
    db.commit()
    db.refresh(db_degree)