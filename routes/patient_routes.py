from fastapi import APIRouter
from database.mongodb import patients_collection

router = APIRouter()

patients = []

@router.post("/add-patient")

def add_patient(name:str, age:int, symptoms:str):

    patient = {
        "name": name,
        "age": age,
        "symptoms": symptoms,
        "priority": "medium"
    }

    patients.append(patient)

    return {"message":"patient added"}


@router.get("/queue")

def patient_queue():

    return patients