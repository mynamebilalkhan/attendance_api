from fastapi import APIRouter
from datetime import datetime
from app.schemas.attendance import CheckInResponse
from app.services.attendance_service import check_in_employee

router = APIRouter()

@router.post("/check-in", response_model=CheckInResponse)
def check_in():
     time = check_in_employee()
     return {
          "message" : "Checked in successfully",
          "time": time
     }