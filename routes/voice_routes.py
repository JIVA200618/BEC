from fastapi import APIRouter
from services.voice_bot_service import generate_consultation_report

router = APIRouter()

@router.get("/generate-report")

def generate_report():

    sample_data = "Patient has fever and cough for 3 days"

    report = generate_consultation_report(sample_data)

    return {"report": report}