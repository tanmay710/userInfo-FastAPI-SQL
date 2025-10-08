from pydantic import BaseModel,Field,EmailStr, field_validator
import re

class UserBase(BaseModel):

    firstname : str = Field(...,min_length=3,description="minimum 3 and maximum 50 characters",max_length=50)
    lastname : str = Field(...,min_length=3,max_length=50)
    email : EmailStr
    username : str 
    password : str = Field(...,min_length=8)
    
    @field_validator("password")
    @classmethod
    def validate_password(cls,v):
        if " " in v :
            raise ValueError("password must not contain spaces")
        regex = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*[\W_]).+$'
        if not re.match(regex, v):
            raise ValueError("Password must contain at least one uppercase, one lowercase, and one special character")
        return v
    
    # @field_validator("username")
    # @classmethod
    # def validate_username(cls,v):
    #     regex = r'^[A-Za-z0-9_]+$'
    #     if not re.match(regex,v):
    #         raise ValueError("Username should only contain letters,numbers and underscores")
    #     if " " in v :
    #         raise ValueError("Username must not contain spaces")
    
