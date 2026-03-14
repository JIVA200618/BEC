# routes/patient.py

from fastapi import APIRouter

router = APIRouter()

@router.get("/patient")
def get_patient():
    return {"message": "patient route working"}