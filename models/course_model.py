from sqlalchemy import Boolean, Date, DateTime,Integer,Column,String,ForeignKey
from sqlalchemy.orm import relationship
from database.database import Base

class Course(Base):
    __tablename__ = "user_courses"

    user_courseId = Column(Integer,primary_key=True,autoincrement=True)
    degreeId = Column(Integer,ForeignKey("Degrees.degreeId"),unique=True,nullable= False)
    totalCredits = Column(Integer,nullable= False)
    requiredCredits = Column(Integer,nullable= False)
    electiveCredits = Column(Integer,nullable= False)
    majorCredits = Column(Integer,nullable= False)
    minorCredits = Column(Integer,nullable= False)
    
    course_degree_relationship = relationship("Degrees",back_populates="degree_course_relationship")
    

