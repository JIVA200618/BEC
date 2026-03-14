from sqlalchemy import Column, Integer, String
from database.db import Base

class Prescription(Base):

    __tablename__ = "prescriptions"

    id = Column(Integer, primary_key=True)

    patient_id = Column(Integer)

    medicines = Column(String)

    dosage = Column(String)