from datetime import date
from pydantic import BaseModel,Field

class CourseBase(BaseModel):
    
    degreeId : int
    totalCredits : int
    requiredCredits : int
    electiveCredits : int
    majorCredits : int
    minorCredits : int