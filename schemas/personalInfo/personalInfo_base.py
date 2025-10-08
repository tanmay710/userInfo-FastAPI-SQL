from pydantic import BaseModel,Field

class PersonalInfoBase(BaseModel):
    
    userid : int 
    middlename : str = Field(...,min_length=1,max_length=50)
    jobTitle : str = Field(...,min_length=1,max_length=50)
    department : str = Field(...,min_length=1,max_length=50)