"""Chunking, embeddings and vector storage for StudyBuddy."""

# Load environment variables before loading Hugging Face dependencies.
from dotenv import load_dotenv

load_dotenv()

from functools import lru_cache  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402
from langchain_core.documents import Document  # noqa: E402
from langchain_text_splitters import RecursiveCharacterTextSplitter  # noqa: E402


# ============================================================
# Configuration
# ============================================================

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

OVERLAP_RATIO = 0.2

CHUNK_SIZE = 1000
DEFAULT_TOP_K = 6

COLLECTION_NAME = "studybuddy"


PROJECT_DIR = Path(__file__).resolve().parents[2]

DATA_PATH = PROJECT_DIR / "data"
DB_PATH = PROJECT_DIR / "chromadb"


# ============================================================
# 1. Document Chunking
# ============================================================

def split_docs(
    docs: list[Document],
    chunk_size: int = CHUNK_SIZE,
) -> list[Document]:
    """Split documents into overlapping chunks."""

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero.")

    chunk_overlap = int(chunk_size * OVERLAP_RATIO)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        add_start_index=True,
    )

    return splitter.split_documents(docs)


# ============================================================
# 2. Embeddings
# ============================================================

@lru_cache(maxsize=1)
def get_embedding_model():
    """Load the embedding model once and reuse it."""

    
    from langchain_huggingface import HuggingFaceEmbeddings

    return HuggingFaceEmbeddings(
        model_name=MODEL_NAME,
        model_kwargs={"device": "cpu"},
    )


def get_embeddings(texts: list[str]) -> list[list[float]]:
    """Generate one embedding vector for each text."""

    if not texts:
        return []

    return get_embedding_model().embed_documents(texts)


# ============================================================
# 3. Cosine Similarity
# ============================================================

def cosine(x, y) -> float:
    """Calculate cosine similarity between two vectors."""

    x = np.asarray(x)
    y = np.asarray(y)

    if x.shape != y.shape:
        raise ValueError("Vectors must have the same dimensions.")

    denom = np.linalg.norm(x) * np.linalg.norm(y)

    if denom == 0:
        return 0.0

    return float(np.dot(x, y) / denom)


# ============================================================
# 4. Chroma Vector Store
# ============================================================

def get_store(
    persist_directory: str | Path = DB_PATH,
    collection_name: str = COLLECTION_NAME,
):
    """Open or create a persistent Chroma vector store."""

    
    from langchain_chroma import Chroma

    return Chroma(
        embedding_function=get_embedding_model(),
        collection_name=collection_name,
        persist_directory=str(persist_directory),
    )


def count_chunks(store) -> int:
    """Return the number of chunks stored in Chroma."""

    return len(store.get(include=[])["ids"])


# ============================================================
# 5. Build Knowledge Base
# ============================================================

def build_index(
    data_path: str | Path = DATA_PATH,
    db_path: str | Path = DB_PATH,
    collection_name: str = COLLECTION_NAME,
    chunk_size: int = CHUNK_SIZE,
    rebuild: bool = False,
    verbose: bool = True,
):
    """
    Build and persist the Chroma vector index.

    Only add documents when the collection is empty.
    Set rebuild=True to replace the existing collection.
    """

    store = get_store(
        persist_directory=db_path,
        collection_name=collection_name,
    )

    # Remove existing collection contents when rebuilding.
    if rebuild:
        store.reset_collection()

        if verbose:
            print("Existing vector collection reset.")

    # Reuse an existing index instead of adding duplicates.
    if store.get(limit=1)["ids"]:
        if verbose:
            print(
                f"Existing ChromaDB collection found: "
                f"{count_chunks(store)} chunks."
            )
            print("Reusing existing vector index.")

        return store

    
    from studybuddy.loaders import load_all

    docs = load_all(str(data_path))

    if not docs:
        raise ValueError(
            f"No documents found in {data_path}."
        )

    # Split documents into chunks.
    chunks = split_docs(docs, chunk_size)

    if not chunks:
        raise ValueError("No chunks were created.")

    if verbose:
        print(f"Loaded {len(docs)} documents.")
        print(f"Created {len(chunks)} chunks.")
        print("Generating embeddings and storing in ChromaDB...")

    # Chroma automatically uses the embedding function
    # to embed the documents before storing them.
    store.add_documents(chunks)

    if verbose:
        print(
            f"Indexing complete. "
            f"{count_chunks(store)} chunks stored."
        )

    return store


# ============================================================
# 6. Retriever
# ============================================================

def get_retriever(
    store=None,
    search_type: str = "similarity",
    k: int = DEFAULT_TOP_K,
    fetch_k: int = 20,
    lambda_mult: float = 0.5,
):
    """
    Create a retriever for similarity search or MMR.

    similarity: Retrieve the most similar chunks.
    mmr: Retrieve relevant but less repetitive chunks.
    """

    if search_type not in {"similarity", "mmr"}:
        raise ValueError(
            "search_type must be 'similarity' or 'mmr'."
        )

    if k <= 0:
        raise ValueError("k must be greater than zero.")

    if search_type == "mmr":
        if fetch_k < k:
            raise ValueError("fetch_k must be greater than or equal to k.")

        if not 0 <= lambda_mult <= 1:
            raise ValueError("lambda_mult must be between 0 and 1.")

    # Reuse a supplied store or build/retrieve the persistent index.
    if store is None:
        store = build_index(verbose=False)

    search_kwargs = {"k": k}

    if search_type == "mmr":
        search_kwargs.update({
            "fetch_k": fetch_k,
            "lambda_mult": lambda_mult,
        })

    return store.as_retriever(
        search_type=search_type,
        search_kwargs=search_kwargs,
    )


# ============================================================
# 7. Source Attribution
# ============================================================

def where(doc: Document) -> str:
    """Return a readable source filename and page number."""

    source = doc.metadata.get("source", "Unknown source")
    filename = Path(source).name

    page = doc.metadata.get("page")

    # PyPDFLoader uses zero-based page numbers.
    if isinstance(page, int) and not isinstance(page, bool):
        return f"{filename} p.{page + 1}"

    return filename