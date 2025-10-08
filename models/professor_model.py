from sqlalchemy import Boolean, Date, DateTime,Integer,Column,String,ForeignKey
from sqlalchemy.orm import relationship
from database.database import Base

class Professor(Base):
    __tablename__ = "professors"

    professorId = Column(Integer,primary_key= True,autoincrement=True)
    professorName = Column(String(255),nullable= False)

    course_list_relationship = relationship("CourseList",back_populates="professor_relationship")