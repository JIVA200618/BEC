from fastapi import APIRouter
from services.ai_engine import process_consultation
from database.mongodb import consultations_collection
from database.mongodb import conversation_collection
from services.report_service import generate_medical_report

router = APIRouter()

@router.post("/process-consultation")

def process(data: dict):

    text = data["conversation"]

    result = process_consultation(text)

    consultations_collection.insert_one({
    "conversation": text,
    "analysis": result
})

def create_report(patient_id: str):

    conversations = list(
        conversation_collection.find({"patient_id": patient_id})
    )

    report = generate_medical_report(conversations)

    return {

        "patient_id": patient_id,
        "medical_report": report
    }