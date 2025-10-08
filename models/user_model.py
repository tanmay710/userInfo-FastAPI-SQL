from sqlalchemy import Boolean,Integer,Column,String
from sqlalchemy.orm import relationship
from database.database import Base

class User(Base):
    __tablename__ = 'users'

    userid = Column(Integer,primary_key=True,index=True,autoincrement=True)
    
    firstname = Column(String(50),nullable= False)
    lastname = Column(String(50),nullable= False)
    email = Column(String(100),unique=True,nullable= False)
    username = Column(String(100),unique= True,nullable= False)
    password = Column(String(255),nullable= False)
    
    personalInfo_relationship  = relationship("PersonalInfo",back_populates="user_relationship")