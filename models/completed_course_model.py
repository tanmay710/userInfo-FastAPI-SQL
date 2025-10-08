from sqlalchemy import Boolean, Date, DateTime,Integer,Column,String,ForeignKey
from sqlalchemy.orm import relationship
from database.database import Base

class CompletedCourse(Base):
    __tablename__ = "completed_course"


    completed_courseId = Column(Integer,primary_key= True,autoincrement= True)
    user_courseId = Column(Integer,ForeignKey("user_courses.user_courseId"))
    courseListId =  Column(Integer,ForeignKey("course_list.courseListId"),nullable= False)
    gradeId = Column(Integer,ForeignKey("grades.gradeId"),nullable= False)
    sem = Column(String(255),nullable= False)
    description = Column(String(255),nullable= False)

    completedCourse_courseList_relationship = relationship("CourseList",back_populates = 'courseList_completedCourse_relationship')
    completedCourse_grade_relationship = relationship("Grades",back_populates= "grade_completedCourse_relationship")
