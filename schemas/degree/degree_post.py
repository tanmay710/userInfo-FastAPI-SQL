from datetime import date
from pydantic import BaseModel,Field

class DegreePost(BaseModel):

    educationId : int 
    institution : str
    degreeName : str
    major : str
    minor : str
    start_date : date
    end_date : date