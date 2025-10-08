from pydantic import BaseModel,ConfigDict

class CompletedCourseUpdate(BaseModel):
    courseListId : int
    gradeId : int
    sem : str
    description : str

    model_config = ConfigDict(from_attributes = True)