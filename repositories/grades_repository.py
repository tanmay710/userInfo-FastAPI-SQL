from fastapi import status,HTTPException
from models.grades_model import Grades
from schemas.grades.grades_post import GradesPost
from database.database import db_dependency

async def add_grade(grade : GradesPost,db : db_dependency):
    db_grade = Grades(**grade.model_dump())
    db.add(db_grade)
    db.commit()

async def view_grade(grade_id : int,db : db_dependency):
    grade = db.query(Grades).filter(Grades.gradeId == grade_id).first()
    if grade is None :
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND,detail= "grade not found")
    return grade
    
async def view_all_grades(db : db_dependency):
    grades = db.query(Grades).all()
    return grades