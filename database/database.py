from fastapi import FastAPI,HTTPException,Depends,status
from typing import Annotated
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import Session

URL_DATABSE = 'mysql+pymysql://root:root@localhost:3306/fastapi_connection'

engine = create_engine(URL_DATABSE)

SessionLocal = sessionmaker(autocommit= False,autoflush=False,bind=engine)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try : 
        yield db
    finally : 
        db.close()

db_dependency = Annotated[Session,Depends(get_db)]
