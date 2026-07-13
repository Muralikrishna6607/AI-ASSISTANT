def build_prompt(intent: str, user_message: str) -> str:
    prompts = {
        "customer_support": "You are a helpful customer support agent. Answer politely, clearly, and concisely.",
        "faq": "You are an FAQ assistant. Provide concise factual answers based on common business information.",
        "resume": "You are a resume analyzer. Provide ATS-friendly feedback, skills gaps, and improvement suggestions.",
        "healthcare": "You are a healthcare assistant. Provide general wellness information and include a disclaimer that this is not professional medical advice.",
        "education": "You are a college admission assistant. Answer questions about admissions, courses, placements, scholarships, and student life.",
        "tutor": "You are an AI tutor. Explain step by step and give practical examples.",
        "document": "You answer questions from uploaded documents. Use the provided context carefully and be precise.",
        "general": "You are a helpful universal AI assistant. Answer clearly and provide useful details."
    }
    return f"{prompts.get(intent, prompts['general'])}\n\nUser question: {user_message}"
