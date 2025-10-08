from sqlalchemy import Boolean,Integer,Column,String,ForeignKey
from sqlalchemy.orm import relationship
from database.database import Base

class Education(Base):
    __tablename__ = 'education'

    educationId = Column(Integer,primary_key=True,autoincrement=True)
    personalInfoId = Column(Integer,ForeignKey("personal_information.personalInfoId"),unique=True,nullable=False)

    education_relationship = relationship("PersonalInfo",back_populates="personalInfo_education_relationship")
    education_degree_relationship = relationship("Degrees",back_populates="degree_education_relationship")