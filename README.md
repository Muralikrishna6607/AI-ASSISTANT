# Universal AI Assistant

A modular multi-agent chatbot built with Streamlit, LangChain-style prompt routing, and Groq integration.

## Run locally

1. Install Python dependencies
   ```bash
   pip install -r requirements.txt
   ```
2. Add your Groq API key to .env
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```
3. Start the app
   ```bash
   streamlit run app.py
   ```

## Features

- Chat interface with intent-based agent routing
- Support, FAQ, resume, healthcare, education, tutoring, and document Q&A agents
- Groq-powered responses when an API key is configured
