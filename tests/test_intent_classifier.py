from utils.intent_classifier import classify_intent


def test_customer_support_intent():
    assert classify_intent("My order hasn't arrived") == "customer_support"


def test_resume_intent():
    assert classify_intent("Review my resume for ATS") == "resume"


def test_healthcare_intent():
    assert classify_intent("What are good exercises for health") == "healthcare"
