from typing import Dict


def classify_intent(user_message: str) -> str:
    text = user_message.lower()
    if any(keyword in text for keyword in ["refund", "order", "shipping", "support", "complaint", "issue", "product"]):
        return "customer_support"
    if any(keyword in text for keyword in ["timing", "office", "payment", "faq", "hours", "location", "price"]):
        return "faq"
    if any(keyword in text for keyword in ["resume", "ats", "skill", "job", "experience", "cv"]):
        return "resume"
    if any(keyword in text for keyword in ["symptom", "medicine", "doctor", "health", "bmi", "nutrition", "exercise"]):
        return "healthcare"
    if any(keyword in text for keyword in ["admission", "college", "scholarship", "placement", "course", "hostel", "eligibility"]):
        return "education"
    if any(keyword in text for keyword in ["python", "sql", "machine learning", "data science", "java", "statistics", "math", "tutor", "learn"]):
        return "tutor"
    if any(keyword in text for keyword in ["document", "pdf", "docx", "txt", "upload", "file", "read"]):
        return "document"
    return "general"
