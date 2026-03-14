def triage(text):

    text = text.lower()

    if "chest pain" in text or "heart pain" in text:
        return "EMERGENCY"

    if "shortness of breath" in text or "breathing problem" in text:
        return "EMERGENCY"

    if "fever" in text or "cold" in text or "cough" in text:
        return "MODERATE"

    return "LOW"