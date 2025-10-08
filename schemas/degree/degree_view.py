from datetime import date
from pydantic import BaseModel,Field
from typing import Optional
class DegreeView(BaseModel):

    educationId : int 
    institution : str
    degreeName : str
    major : str
    minor : str
    start_date : date
    end_date : date
    credits : Optional[int] = None
    gpa : Optional[float] = None