from sqlalchemy import insert, select
from fastapi import FastAPI,HTTPException,Depends,status
from database.database import db_dependency
import models.degree_honors_model 

degree_honors_model = models.degree_honors_model
async def add_degree_honors(degree_Id : int, honors_Id : int,db : db_dependency):
    db_degree_honors = degree_honors_model.Degree_Honors(
        degreeId = degree_Id,
        honorsId = honors_Id
    )
    db.add(db_degree_honors)
    db.commit()

async def view_degree_honors(degree_id : int,db : db_dependency):
    honors = db.query(degree_honors_model.Degree_Honors).filter(degree_honors_model.Degree_Honors.degreeId == degree_id).all()
    if honors is None :
        raise HTTPException(status_code= 404,detail = "No honors found")
    return honors