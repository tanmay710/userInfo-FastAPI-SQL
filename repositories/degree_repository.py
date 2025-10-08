from fastapi import FastAPI,HTTPException,Depends,status
from database.database import db_dependency
import models.degree_model
from schemas.degree import degree_post,degree_view
import models.education_model

degree_model = models.degree_model
degree_post_object = degree_post.DegreePost
degree_view = degree_view.DegreeView
education_model = models.education_model

async def create_degree(education_id : int,degree_post : degree_post_object,db : db_dependency):
    db_education = db.query(education_model.Education).filter(education_model.Education.educationId == education_id).first()
    db_degree = degree_model.Degrees(**degree_post.model_dump())
    if db_education is None :
        raise HTTPException(status_code=404,detail="education info not found")
    db.add(db_degree)
    db.commit()

async def view_all_degrees(education_id : int,db : db_dependency):
    db_degrees = db.query(degree_model.Degrees).filter(degree_model.Degrees.educationId == education_id).all()
    if db_degrees is None :
        raise HTTPException(status_code=404,detail="Degree info not found") 
    return db_degrees

async def view_degree(degree_id : int , db : db_dependency):
    db_degree = db.query(degree_model.Degrees).filter(degree_model.Degrees.degreeId == degree_id).first()
    if db_degree is None : 
        raise HTTPException(status_code=404,detail="Degree info not found")
    return db_degree
