from pydantic import BaseModel
from datetime import datetime

class CheckInResponse(BaseModel):
    message: str
    time: datetime