from pydantic import BaseModel,Field
from typing import Optional
class CourseUpdate(BaseModel):
    
    totalCredits : Optional[ int ]=None
    requiredCredits : Optional[ int ]=None
    electiveCredits : Optional[ int ]=None
    majorCredits : Optional[ int ]=None
    minorCredits : Optional[ int ]=None