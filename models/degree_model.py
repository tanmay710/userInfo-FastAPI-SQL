from sqlalchemy import Boolean, Date, DateTime,Integer,Column,String,ForeignKey,Float
from sqlalchemy.orm import relationship
from database.database import Base
from models.degree_honors_model import Degree_Honors
class Degrees(Base):
    __tablename__ = 'Degrees'

    degreeId = Column(Integer,primary_key=True,autoincrement=True)
    educationId = Column(Integer,ForeignKey("education.educationId"),nullable= False)
    institution = Column(String(255),nullable= False)
    degreeName = Column(String(255),nullable= False)
    major = Column(String(255),nullable= False)
    minor = Column(String(255),nullable= False)
    start_date = Column(Date,nullable= False)
    end_date = Column(Date,nullable= False)
    gpa = Column(Float)
    credits = Column(Integer)
    degree_education_relationship = relationship("Education",back_populates="education_degree_relationship")
    degreeHonors_relationship = relationship("Degree_Honors",back_populates="degree")
    degree_course_relationship = relationship("Course",back_populates="course_degree_relationship")

    # degree_honors_relationship = relationship("Honors",secondary= degree_honors,back_populates="honors_degree_relationship")
