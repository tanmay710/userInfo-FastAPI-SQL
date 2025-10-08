from pydantic import BaseModel,Field,EmailStr

class HonorsBase(BaseModel):
    honors_name : str