from fastapi import APIRouter
from database.mongodb import consultations_collection
from services.report_service import generate_report
from fastapi import APIRouter, UploadFile, File
import shutil

router = APIRouter()

@router.post("/consultations")

def add_consultation(data: dict):

    consultations_collection.insert_one(data)

    return {"message":"Consultation saved"}


@router.get("/consultations")

def get_consultations():

    consultations = list(consultations_collection.find({}, {"_id":0}))

    return consultations

@router.post("/upload-audio")

async def upload_audio(file: UploadFile = File(...)):

    path = f"storage/audio/{file.filename}"

    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {"message":"audio uploaded"}