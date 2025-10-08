from fastapi import HTTPException,status
from schemas.professor.professor_base import ProfessorBase
from database.database import db_dependency
from models.professor_model import Professor
async def add_professor(professor : ProfessorBase,db : db_dependency):
    db_prof = Professor(**professor.model_dump())
    db.add(db_prof)
    db.commit()

async def view_professor(professor_id : int,db : db_dependency):
    prof = db.query(Professor).filter(Professor.professorId == professor_id).first()
    if prof is None :
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND,detail="Professor not found")
    return prof

async def view_all_professors(db : db_dependency):
    profs = db.query(Professor).all()
    return profs