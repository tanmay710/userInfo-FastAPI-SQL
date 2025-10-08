from sqlalchemy import Boolean,Integer,Column,String,ForeignKey
from sqlalchemy.orm import relationship
from database.database import Base

class CourseList(Base):
    __tablename__ = "course_list"

    courseListId = Column(Integer,primary_key= True,autoincrement=True)
    course_name = Column(String(255),nullable= False)
    course_credits = Column(Integer,nullable= False)
    professorId = Column(Integer,ForeignKey("professors.professorId"),nullable= False)
    
    professor_relationship = relationship("Professor",back_populates="course_list_relationship")
    courseList_completedCourse_relationship = relationship("CompletedCourse",back_populates="completedCourse_courseList_relationship")
    
