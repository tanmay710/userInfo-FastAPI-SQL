from pydantic import BaseModel,field_validator
import re

class UserPasswordUpdate(BaseModel):
    previousPassword : str
    password : str

    @field_validator("password")
    @classmethod
    def validate_password(cls,v):
        if " " in v :
            raise ValueError("password must not contain spaces")
        regex = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*[\W_]).+$'
        if not re.match(regex, v):
            raise ValueError("Password must contain at least one uppercase, one lowercase, and one special character")
        return v
    