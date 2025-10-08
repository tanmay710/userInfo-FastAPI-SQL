from pydantic import BaseModel, ConfigDict

class PersonalInfoView(BaseModel):
    middlename : str
    department : str
    jobTitle : str

    model_config = ConfigDict(from_attributes = True)