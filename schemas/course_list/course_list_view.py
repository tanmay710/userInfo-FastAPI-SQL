from pydantic import BaseModel,ConfigDict

class CourseListView(BaseModel):
     course_name : str
     course_credits : int 
     professorId : int

     model_config = ConfigDict(from_attributes= True)