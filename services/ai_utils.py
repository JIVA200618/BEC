import requests
import os
from dotenv import load_dotenv
import ollama


def ask_ai(prompt):

    try:
        response = ollama.chat(
            model="phi3",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        return response["message"]["content"]

    except Exception as e:
        print("Ollama error:", e)
        return "AI service temporarily unavailable"


def generate_consultation_report(data):

    report = f"""
AI Telemedicine Consultation Report

Patient Symptoms:
{data}

AI Diagnosis:
(Generated using AI)

Recommendations:
- Consult a doctor if symptoms persist
- Follow medication guidance
"""

    return report
