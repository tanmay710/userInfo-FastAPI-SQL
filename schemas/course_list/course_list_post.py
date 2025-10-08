from pydantic import BaseModel, Field

class CourseListPost(BaseModel):
    course_name : str
    course_credits : int = Field(...,ge=4,le=5)
    professorId : int