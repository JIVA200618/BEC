from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from dotenv import load_dotenv
import requests
import os
from routes import voice_routes

load_dotenv()

# Import routers
from routes import (
    auth_routes,
    patient_routes,
    doctor_routes,
    consultation_routes,
    ai_routes,
    audio_routes,
    realtime_routes,
    voice_bot_routes,
    telemedicine_routes
)

app = FastAPI(title="AIvaCare Platform")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(auth_routes.router, prefix="/auth")
app.include_router(patient_routes.router, prefix="/patient")
app.include_router(doctor_routes.router, prefix="/doctor")
app.include_router(consultation_routes.router, prefix="/consultation")
app.include_router(ai_routes.router, prefix="/ai")
app.include_router(audio_routes.router, prefix="/audio")
app.include_router(realtime_routes.router, prefix="/realtime")
app.include_router(voice_bot_routes.router, prefix="/voice")
app.include_router(telemedicine_routes.router, prefix="/telemedicine")
app.include_router(voice_routes.router, prefix="/voice")

# Store conversation
conversation = []


class Message(BaseModel):
    message: str


# Medical keywords
medical_keywords = [
    "fever","cold","cough","headache","migraine","sore throat","flu","infection",
    "pain","body pain","muscle pain","joint pain","back pain","chest pain","stomach pain",
    "vomiting","nausea","diarrhea","constipation","bloating","gas","indigestion",
    "fatigue","weakness","dizziness","fainting","loss of appetite","weight loss",
    "blood pressure","hypertension","diabetes","blood sugar",
    "asthma","breathing problem","shortness of breath","wheezing",
    "allergy","rash","itching","swelling",
    "burn","injury","fracture","cut","wound","bleeding",
    "heart","palpitations","heart attack",
    "kidney","urine problem","urinary infection",
    "liver","jaundice","hepatitis",
    "pregnancy","menstrual","period pain",
    "mental health","anxiety","stress","depression","insomnia",
    "covid","viral infection","bacterial infection",
    "medicine","tablet","drug","dosage","prescription",
    "symptom","diagnosis","treatment","therapy","doctor","hospital"
]


def is_medical_query(text):
    text = text.lower()
    return any(keyword in text for keyword in medical_keywords)


def generate_report_internal():

    text = ""
    for msg in conversation:
        text += f"{msg['role']}: {msg['content']}\n"

    try:

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": f"""
Analyze this medical conversation and generate a structured doctor report.

Conversation:
{text}

Format:

Patient Symptoms:
Possible Condition:
Risk Level:
Recommended Action:
""",
                "stream": False
            }
        )

        return response.json()["response"]

    except Exception as e:
        return f"Error generating report: {str(e)}"


@app.post("/chat")
def chat(data: Message):

    try:

        user_message = data.message.lower()

        # Trigger report
        if "generate report" in user_message or "finish consultation" in user_message:
            report = generate_report_internal()
            return {"response": report}

        # Reject non-medical
        if not is_medical_query(user_message):
            return {
                "response": "I am JIVA, an AI medical assistant. I can only answer health related questions."
            }

        # Save patient message
        conversation.append({
            "role": "patient",
            "content": user_message
        })

        # Call Ollama
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": f"""
You are JIVA, a professional telemedicine assistant.

Only respond to medical questions about symptoms, diseases, medicines, or treatments.

Patient message:
{user_message}

Ask follow-up medical questions if necessary.
""",
                "stream": False
            }
        )

        ai_reply = response.json()["response"]

        # Save AI response
        conversation.append({
            "role": "ai",
            "content": ai_reply
        })

        return {"response": ai_reply}

    except Exception as e:
        return {"response": f"System error: {str(e)}"}


@app.get("/generate-report")
def generate_report():

    report_text = generate_report_internal()

    file_path = "medical_report.pdf"

    styles = getSampleStyleSheet()
    elements = []

    elements.append(Paragraph("AIvaCare Medical Report", styles['Title']))
    elements.append(Spacer(1, 20))
    elements.append(Paragraph(report_text.replace("\n", "<br/>"), styles['BodyText']))

    pdf = SimpleDocTemplate(file_path)
    pdf.build(elements)

    return {
        "message": "Report generated",
        "report": report_text,
        "file": file_path
    }


@app.get("/test")
def test():
    return {
        "message": "AIvaCare backend running",
        "status": "OK"
    }