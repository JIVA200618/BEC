from fastapi import APIRouter, UploadFile
from services.voice_bot_service import process_voice_chat

router = APIRouter()

def generate_consultation_report(data):

    report = f"""
    AI Consultation Report

    Symptoms:
    {data}

    Advice:
    Please consult a doctor if symptoms persist.
    """

    return report