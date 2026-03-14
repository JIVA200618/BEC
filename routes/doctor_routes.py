

from fastapi import APIRouter
from services.ai_engine import analyze_consultation

router = APIRouter()

@router.post("/confirm-consultation")

def confirm(transcript:str):

    result = analyze_consultation(transcript)

    return {
        "prescription": result
    }