from pydantic import BaseModel,ConfigDict

class GradesView(BaseModel):
    grade : str
    quality_point : float