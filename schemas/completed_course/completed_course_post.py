from pydantic import BaseModel,ConfigDict

class CompletedCoursePost(BaseModel):

    user_courseId : int
    courseListId : int
    gradeId : int
    sem : str
    description : str

    model_config = ConfigDict(from_attributes = True)