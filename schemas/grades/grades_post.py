from pydantic import BaseModel,Field

class GradesPost(BaseModel):

    grade : str = Field(...,max_length=2)
    quality_point : float = Field(...,ge=0,le=5)
