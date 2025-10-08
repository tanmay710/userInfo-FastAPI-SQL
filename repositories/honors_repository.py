from fastapi import FastAPI,HTTPException,Depends,status
import models.honors_model
from schemas.honors.honors_base import HonorsBase
from database.database import db_dependency

honors_base_object = HonorsBase
honors_model = models.honors_model

async def createHonors(honor : honors_base_object,db : db_dependency):
    db_honors = honors_model.Honors(**honor.model_dump())
    db.add(db_honors)
    db.commit()

async def viewAllHonors(db : db_dependency):
    db_honors = db.query(honors_model.Honors).all()
    return db_honors