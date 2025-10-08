from pydantic import BaseModel,Field,EmailStr

class DegreeHonors(BaseModel):
    degreeId : int
    honorsId : int
    