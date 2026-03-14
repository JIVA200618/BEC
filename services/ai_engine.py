from fastapi import APIRouter
from services.medical_extractor import extract_medical_info
from services.triage_engine import triage
from services.summary_generator import generate_summary
from services.drug_checker import check_interactions
import os
from services.ai_utils import ask_ai, generate_consultation_report
from services.ai_utils import ask_ai
from fastapi import UploadFile
import google.generativeai as genai
from dotenv import load_dotenv
load_dotenv()

def analyze_consultation(transcript: str):

    prompt = f"""
    Analyze this doctor-patient consultation transcript.

    Extract the following:

    Symptoms
    Possible Diagnosis
    Suggested Medicines
    Treatment Advice

    Transcript:
    {transcript}
    """

    result = ask_ai(prompt)

    return result

def process_consultation(audio_file):

    # AI response
    response = model.generate_content(text)

    ai_reply = response.text

    # triage risk detection
    risk = triage(text)

    return {
        "ai_response": ai_reply,
        "risk_level": risk
    }

router = APIRouter()

@router.post("/voice-chat")
async def voice_chat(file: UploadFile):
    return process_voice_chat(file.file)


@router.get("/generate-report")
def generate_report():
    report = generate_consultation_report()
    return {"report_file": report}