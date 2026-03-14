from sqlalchemy import Column, Integer, String
from database.db import Base

class Consultation(Base):

    __tablename__ = "consultations"

    id = Column(Integer, primary_key=True)

    patient_id = Column(Integer)

    transcript = Column(String)

    status = Column(String)