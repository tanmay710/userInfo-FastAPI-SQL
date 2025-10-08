from sqlalchemy import Boolean,Integer,Column,String,ForeignKey
from sqlalchemy.orm import relationship
from database.database import Base


class PersonalInfo(Base):
    __tablename__ = 'personal_information'

    personalInfoId = Column(Integer,primary_key=True,autoincrement=True)
    userid = Column(Integer,ForeignKey("users.userid"),unique=True,nullable= False)

    middlename = Column(String(255),nullable=False)
    jobTitle = Column(String(50),nullable=False)
    department = Column(String(50),nullable=False)

    user_relationship = relationship("User",back_populates= "personalInfo_relationship")
    personalInfo_education_relationship = relationship("Education",back_populates="education_relationship")
    