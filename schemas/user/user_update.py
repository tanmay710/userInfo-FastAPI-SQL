from pydantic import BaseModel,Field,EmailStr

class UserUpdate(BaseModel):

    firstname : str 
    lastname : str 
    email : EmailStr