import os
import requests
from dotenv import load_dotenv

load_dotenv()


def _get_local_fallback(prompt: str) -> str:
    text = prompt.lower()

    if any(keyword in text for keyword in ["recipe", "cook", "curry", "dish", "meal"]):
        if "chicken curry" in text:
            return (
                "Here’s a simple chicken curry recipe:\n"
                "Ingredients: chicken, onion, garlic, ginger, curry powder, tomatoes, coconut milk, oil, salt, and cilantro.\n"
                "Steps: 1) Sauté onion, garlic, and ginger. 2) Add curry powder and tomatoes. 3) Add chicken and cook until browned. 4) Pour in coconut milk and simmer until tender. 5) Season and garnish with cilantro."
            )
        return "I can help with that. Share the dish name and I’ll give you a simple recipe with ingredients and steps."

    if any(keyword in text for keyword in ["resume", "cv", "ats", "job", "experience", "skill"]):
        return "I can help review a resume. Upload it or paste the text, and I’ll suggest ATS-friendly improvements."

    if any(keyword in text for keyword in ["symptom", "medicine", "doctor", "health", "nutrition", "exercise", "bmi"]):
        return "I can share general wellness guidance, but this is not medical advice. Tell me your concern and I’ll provide general information."

    if any(keyword in text for keyword in ["admission", "college", "scholarship", "placement", "course", "hostel", "eligibility"]):
        return "I can help with college admissions guidance. Tell me your country, program, or goals, and I’ll give a clear overview."

    if any(keyword in text for keyword in ["python", "sql", "java", "math", "statistics", "machine learning", "learn", "tutor"]):
        return "I can explain that topic step by step. Share the subject or problem, and I’ll break it down simply."

    if any(keyword in text for keyword in ["document", "pdf", "docx", "txt", "upload", "file", "read", "summary"]):
        return "You can upload a document, and I can summarize it or answer questions about it."

    if any(keyword in text for keyword in ["hello", "hi", "hey"]):
        return "Hello! I can help with FAQs, resumes, healthcare, admissions, tutoring, and document Q&A."

    return (
        "I can help with that. If you want a quick answer, tell me the topic or upload a file, and I’ll guide you. "
        "For live Groq responses, add a valid GROQ_API_KEY to your .env file."
    )


def generate_response(prompt: str, model: str = "llama-3.3-70b-versatile") -> str:
    api_key = os.getenv("GROQ_API_KEY", "").strip()
    if not api_key or api_key == "your_groq_api_key_here":
        return _get_local_fallback(prompt)

    try:
        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            json={
                "model": model,
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.7,
            },
            timeout=30,
        )
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"].strip()
    except Exception:
        return _get_local_fallback(prompt)
