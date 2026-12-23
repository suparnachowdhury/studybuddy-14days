import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

DEFAULT_PROVIDER = "groq"
DEFAULT_GROQ_MODEL = "openai/gpt-oss-120b"
DEFAULT_OLLAMA_MODEL = "llama3.2:1b"

def get_llm():
    load_dotenv()  # reads GROQ_API_KEY from .env

    provider = os.getenv("LLM_PROVIDER", DEFAULT_PROVIDER).strip().lower()

    temperature = float(os.getenv("LLM_TEMPERATURE", "0.3"))

    if not 0.0 <= temperature <= 1.0:
        raise ValueError("LLM_TEMPERATURE must be between 0.0 and 1.0.")
    
    if provider == "groq":
        if not os.getenv("GROQ_API_KEY"):
            raise ValueError("GROQ_API_KEY is missing. Add it to your .env file.")
        model_name = os.getenv("GROQ_LLM_MODEL", DEFAULT_GROQ_MODEL)
        return ChatGroq(model=model_name, temperature=temperature)
    
    if provider == "ollama":
        model = os.getenv("OLLAMA_LLM_MODEL", DEFAULT_OLLAMA_MODEL)
        return ChatOllama(model=model, temperature=temperature)

