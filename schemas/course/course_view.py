from pydantic import BaseModel,ConfigDict

class CourseView(BaseModel):
    degreeId : int
    totalCredits : int
    requiredCredits : int
    electiveCredits : int
    majorCredits : int
    minorCredits : int

    model_config = ConfigDict(from_attributes= True)