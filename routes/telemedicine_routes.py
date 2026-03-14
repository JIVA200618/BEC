from fastapi import APIRouter

router = APIRouter()

@router.get("/dashboard")
def doctor_dashboard():
    return {"message": "Doctor dashboard working"}