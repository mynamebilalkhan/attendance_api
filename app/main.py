from fastapi import FastAPI
from app.api.v1 import auth, attendance

app = FastAPI(title="Attendance API", version="1.0.0")

app.include_router(
     auth.router,
     prefix="/api/v1/auth",
     tags=["Auth"]
)

app.include_router(
     attendance.router,
     prefix="/api/v1/attendance",
     tags=["Attendance"]
)

@app.get("/")
def health_check():
     return { "status": "ok" }