from sqlalchemy import Boolean,Integer,Column,String,ForeignKey,Float
from sqlalchemy.orm import relationship
from database.database import Base

class Grades(Base):
    __tablename__ = "grades"

    gradeId = Column(Integer,primary_key= True,autoincrement= True)
    grade  = Column(String(2),nullable= False,unique= True)
    quality_point = Column(Float,nullable= False,unique= True)

    grade_completedCourse_relationship = relationship("CompletedCourse",back_populates="completedCourse_grade_relationship")
    