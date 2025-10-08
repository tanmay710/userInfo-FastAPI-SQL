from pydantic import BaseModel,Field,EmailStr

class UserView(BaseModel):

    firstname : str 
    lastname : str 
    username : str
    email : EmailStr