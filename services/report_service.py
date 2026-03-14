from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet


def generate_medical_report(patient_data):

    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("AI Telemedicine Medical Report", styles["Title"]))
    story.append(Spacer(1, 20))
    story.append(Paragraph(patient_data, styles["Normal"]))

    file_name = "medical_report.pdf"

    pdf = SimpleDocTemplate(file_name)

    pdf.build(story)

    return file_name


def generate_report(patient_data):

    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("Consultation Report", styles["Title"]))
    story.append(Spacer(1, 20))
    story.append(Paragraph(patient_data, styles["Normal"]))

    file_name = "consultation_report.pdf"

    pdf = SimpleDocTemplate(file_name)

    pdf.build(story)

    return file_name