from pydantic import BaseModel,ConfigDict

class ProfessorView(BaseModel):
    professorName : str

    model_config = ConfigDict(from_attributes= True)