from dotenv import load_dotenv
from langchain_groq import ChatGroq

def get_llm():
    load_dotenv()  # reads GROQ_API_KEY from .env

    # Pick a current model from console.groq.com/docs/models
    llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.4)
    return llm