"""Chunking, embeddings and similarity for StudyBuddy."""

# load_dotenv() must run before the Hugging Face imports so HF_TOKEN is seen.
from dotenv import load_dotenv

load_dotenv()

from functools import lru_cache  # noqa: E402
import numpy as np  # noqa: E402
from langchain_core.documents import Document  # noqa: E402
from langchain_huggingface import HuggingFaceEmbeddings  # noqa: E402
from langchain_text_splitters import RecursiveCharacterTextSplitter  # noqa: E402

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
OVERLAP_RATIO = 0.2


def split_docs(docs: list[Document], chunk_size: int) -> list[Document]:
    """Split documents into overlapping chunks."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=int(chunk_size * OVERLAP_RATIO),
    )
    return splitter.split_documents(docs)


@lru_cache(maxsize=1)
def get_embedding_model() -> HuggingFaceEmbeddings:
    """Load the embedding model on first use, then reuse it."""
    return HuggingFaceEmbeddings(model_name=MODEL_NAME)


def get_embeddings(texts: list[str]) -> list[list[float]]:
    """Return one embedding vector for each text."""
    if not texts:
        return []
    return get_embedding_model().embed_documents(texts)


def cosine(x, y) -> float:
    """Return the cosine similarity of two vectors."""
    denom = np.linalg.norm(x) * np.linalg.norm(y)
    return float(np.dot(x, y) / denom) if denom else 0.0


