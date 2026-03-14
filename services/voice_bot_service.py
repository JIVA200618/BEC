from services.speech_to_text import speech_to_text
from services.ai_utils import ask_ai
from services.report_service import generate_medical_report

from services.triage_engine import triage

conversation_memory = []

def process_voice_chat(audio_file):

    # Step 1: convert voice → text
    patient_text = speech_to_text(audio_file)

    # Step 2: AI response
    ai_response = ask_ai(patient_text)
    risk_level = analyze_symptoms(patient_text)

    # Save conversation
    conversation_memory.append({
        "patient": patient_text,
        "ai": ai_response
    })

    return {
    "subtitle": patient_text,
    "ai_response": ai_response,
    "risk_level": risk_level
}
def generate_consultation_report(data):

    report = f"""
    AI Consultation Report

    Symptoms:
    {data}

    Advice:
    Drink fluids and consult doctor if symptoms persist.
    """

    return report
