# Day 14 — Production RAG with NVIDIA NIMs and n8n

## 1. Key Concepts

### NVIDIA NIM

NVIDIA NIM (NVIDIA Inference Microservices) provides optimized AI model inference endpoints. Models can be accessed through [NVIDIA Build](https://build.nvidia.com/) or deployed using self-hosted containers. Hosted endpoints support OpenAI-compatible APIs.

### Production RAG Architecture

A production RAG system separates two workflows:

- **Ingestion:** Load documents, split them into chunks, generate embeddings, and store them in a vector database. This happens when documents are added or updated.
- **Retrieval & Generation:** Receive a question, retrieve the most relevant chunks (top-k), and generate an answer using the retrieved context.

Separating these workflows avoids repeatedly processing the same documents.

### Persistent Vector Databases

Qdrant provide persistent vector storage, collections, similarity search, and metadata support. Unlike a Simple Vector Store, persistent databases retain data independently of individual workflow executions.

Important settings:
- Chunk size: `1000`
- Chunk overlap: `200`
- Metadata: `file_name`
- Use stable document and chunk IDs, upserts, and content tracking to prevent duplicate embeddings.

### Connecting NVIDIA NIMs in n8n

Configured NVIDIA Nemotron Credentials:

- Base URL: `https://integrate.api.nvidia.com/v1`
- API key: My `nvapi-` key.
- Model: `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning`

Connect the NVIDIA Nemotron Chat Model node to the AI Agent's Chat Model input.

### Connecting the Vector Database

Connected Qdrant Vector Store to the AI Agent using **Retrieve Documents (As Tool for AI Agent)** mode.

The agent should:
- Use retrieved documents to answer questions.
- Avoid unsupported claims.
- Cite relevant source documents.
- Respond "I don't know" when the knowledge base does not contain the answer.
- Never cite unrelated documents.

---

# StudyBuddy RAG: Results

## Setup

**Workflow 1 (Ingestion):** Form Trigger → Qdrant Vector Store (insert) with Default Data Loader, Recursive Character Text Splitter (1000 / 200) and Google Gemini Embeddings.
![Day 14 Ingestion Workflow](images/day14_ingestion_workflow.png)

**Workflow 2 (RAG Agent):** Chat Trigger → AI Agent with NVIDIA Nemotron Chat Model, Simple Memory and Qdrant Vector Store (retrieve as tool).

| Setting           | Value                                                     |
| ----------------- | --------------------------------------------------------- |
| Chat model        | `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning`           |
| Embedding model   | `models/gemini-embedding-2` (3072 dimensions)             |
| Qdrant collection | `studybuddy_knowledge`                                    |
| Source metadata   | `file_name`                                               |
| Notes uploaded    | `Basic_Python_Introduction.pdf`, `Basic_Python_Lists.pdf` |

![Day 14 Agent Workflow](images/day14_agent_workflow.png)
## Test results

| # | Question                                     | Answer                                                                                                                                        | Source cited                    | Result  |
| - | -------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------- | ------- |
| 1 | What is Python and who created it?           | Python is a high-level programming language created by Guido van Rossum.                                                                      | `Basic_Python_Introduction.pdf` | Pass    |
| 2 | What is Python widely used for?              | Data analysis and machine learning, web development, automation of repetitive tasks, scientific research, and AI and software development.    | `Basic_Python_Introduction.pdf` | Pass    |
| 3 | What is a list in Python?                    | An ordered, mutable collection that allows duplicates and mixed data types. Items can be accessed by index, sliced, concatenated or repeated. | `Basic_Python_Lists.pdf`        | Pass    |
| 4 | Who won the 2022 FIFA World Cup? (unrelated) | I don't know. This is not in your notes.                                                                                                      | `Basic_Python_Introduction.pdf` | Partial |

## Observations

- Questions 1 to 3 were answered from the notes and cited the matching PDF.
- On question 4 the agent refused correctly, but still attached a source that has nothing to do with the question.
- In an earlier run of question 4 it gave no source, but it also skipped the Qdrant search.

## Problems fixed along the way

- The NVIDIA embedding model I first selected returned a 410 error, so I switched to Gemini embeddings.
- Citations first showed `blob`. Saving the file name as `file_name` metadata fixed it.

---

## Final Reflection

StudyBuddy v1.0 brings together document ingestion, embeddings, persistent vector storage, retrieval, and AI-powered answer generation.

The project demonstrated that a reliable RAG system needs more than correct answers. It must also retrieve relevant information, provide accurate citations, and recognize when the knowledge base does not contain an answer.

**Status:** StudyBuddy v1.0 — Completed