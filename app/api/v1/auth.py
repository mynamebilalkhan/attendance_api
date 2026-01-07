from fastapi import APIRouter, HTTPException
from app.schemas.auth import LoginRequest, LoginResponse
from app.services.auth_service import login_user

router = APIRouter()

@router.get("/login", response_model=LoginResponse)
def login(data: LoginRequest):
     try: 
          token = login_user(data.email, data.password)
          return {"access_token": token}
     except ValueError as e:
          return HTTPException(status_code=401, detail=str(e))