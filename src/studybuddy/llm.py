
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

DEFAULT_PROVIDER = "groq"
DEFAULT_GROQ_MODEL = "openai/gpt-oss-120b"
DEFAULT_OLLAMA_MODEL = "llama3.2:1b"


def get_llm():
    """Create and return the configured chat model."""

    # Read configuration
    provider = os.getenv(
        "LLM_PROVIDER", DEFAULT_PROVIDER
    ).strip().lower()

    model_temperature = os.getenv(
        "LLM_TEMPERATURE", "0.3"
    )

    
    try:
        temperature = float(model_temperature)
    except ValueError as exc:
        raise ValueError(
            "LLM_TEMPERATURE must be a valid number."
        ) from exc

    if not 0.0 <= temperature <= 1.0:
        raise ValueError(
            "LLM_TEMPERATURE must be between 0.0 and 1.0."
        )

    # Groq provider
    if provider == "groq":

        if not os.getenv("GROQ_API_KEY"):
            raise ValueError(
                "GROQ_API_KEY is missing. "
                "Add it to your .env file."
            )

        from langchain_groq import ChatGroq

        model = os.getenv(
            "GROQ_LLM_MODEL", DEFAULT_GROQ_MODEL
        )

        return ChatGroq(
            model=model,
            temperature=temperature,
            max_tokens=1024,
            timeout=30,
            max_retries=2
        )

    # Ollama provider
    elif provider == "ollama":

        from langchain_ollama import ChatOllama

        model = os.getenv(
            "OLLAMA_LLM_MODEL", DEFAULT_OLLAMA_MODEL
        )

        return ChatOllama(
            model=model,
            temperature=temperature,
            num_predict=1024
        )

    
    raise ValueError(
        f"Unsupported LLM_PROVIDER: {provider}. "
        "Choose 'groq' or 'ollama'."
    )
