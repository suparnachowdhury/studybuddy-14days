# StudyBuddy — 14 Days of AI Agents

**Building a Python Study Assistant, One AI Concept at a Time**

[![GitHub](https://img.shields.io/badge/GitHub-Repository-black?logo=github)](https://github.com/suparnachowdhury/studybuddy-14days)

StudyBuddy is a beginner-friendly AI study assistant designed to help learners understand Python for Data Science through explanations, revision points, flashcards, quizzes, and document-grounded question answering.

This project was developed as part of the **14 Days of AI Agents Challenge**, organized by **Indian Data Club and Codebasics**.

Over 14 days, I explored how to build AI applications using Python, LangChain, LLMs, embeddings, vector databases, RAG, AI agents, and n8n.

The project evolved from a simple LLM-powered learning assistant into a document-grounded RAG application with persistent vector storage and NVIDIA Nemotron.

---

## Project Goals

The main goal was to build a learning assistant that:

- Explains Python concepts in simple, beginner-friendly language.
- Helps learners revise concepts using key points and flashcards.
- Generates structured learning materials.
- Answers questions using uploaded study documents.
- Retrieves relevant information and provides source references.
- Recognizes when the available knowledge base does not contain an answer.

The focus was not just on generating answers, but on understanding how to build more useful, reliable, and grounded AI applications.

---

## Project Evolution

StudyBuddy developed through three stages:

### 1. LLM-powered learning assistant

Started with LLM fundamentals, prompt templates, LangChain chains, structured outputs, and conversational memory.

### 2. Retrieval-Augmented Generation (RAG)

Introduced document loading, chunking, embeddings, semantic search, ChromaDB, retrieval, and source-grounded answers.

### 3. AI agents and production-oriented RAG

Explored tool-using agents with Groq and n8n, then built separate document ingestion and retrieval workflows using Qdrant and NVIDIA Nemotron.

---

## Technologies and Tools

| Category | Technologies |
|---|---|
| Programming | Python |
| LLM frameworks | LangChain |
| Application interface | Streamlit |
| LLM providers | Groq, Ollama, NVIDIA NIM |
| Models | GPT-OSS, Llama 3.2, NVIDIA Nemotron |
| Embeddings | Google Gemini Embeddings |
| Vector databases | ChromaDB, Qdrant |
| Workflow automation | n8n |
| Document processing | PDF and text loaders, Recursive Character Text Splitter |
| Data validation | Pydantic |
| Version control | Git and GitHub |

---

## 14-Day Learning Journey

### Phase 1 — Understanding LLMs and Building the Foundation

**Days 1–3: LLM fundamentals and model experimentation**

Explored the foundations of AI applications, LLM providers, model selection, and the difference between cloud-hosted and locally running models.

Experimented with Groq and Ollama to compare response quality and speed.

### Phase 2 — LangChain and Structured AI Outputs

**Days 4–7: Building the StudyBuddy application**

Key concepts and implementations:

- Prompt templates and LangChain Expression Language (LCEL).
- Chaining prompts, models, and output parsers.
- Two-step learning workflows: explanations followed by revision points.
- Structured outputs using Pydantic.
- Flashcard and quiz generation.
- Conversational memory and chat history.
- Streamlit interface with explanation and flashcard features.

![Day 7 StudyBuddy App](daily/images/day07_Studybuddy_app.png)

### Phase 3 — Document Processing and RAG

**Days 8–11: Building a document-grounded assistant**

Explored document ingestion, text splitting, embeddings, vector search, and retrieval.

Key implementations:

- Document loading and text chunking.
- Embeddings and semantic similarity.
- ChromaDB vector storage.
- Retriever configuration, top-k retrieval, and Maximum Marginal Relevance (MMR).
- RAG architecture: Retrieve, Augment, Generate.
- Source and page references in answers.
- Fallback responses when answers are not present in the uploaded notes.

**Day 10 — ChromaDB semantic search**

Tested five questions against the document collection. Relevant passages appeared within the top three results.

Experimented with different retrieval settings:
- Increasing k to 6 introduced more unrelated chunks.
- MMR increased result variety but sometimes reduced focus.

**Day 11 — StudyBuddy v0.2: Ask My Notes**

Built a RAG chatbot using Streamlit.

Tested seven questions:
- Five answerable questions.
- Two unanswerable questions.

All seven tests passed, including the expected fallback for questions not covered by the notes.

![Day 11 StudyBuddy v2.0](daily/images/day11_studybuddyv2_0.png)

### Phase 4 — AI Agents and Production-Oriented RAG

**Days 12–14: Tool use, workflow automation, and production architecture**

Explored AI agents, tool integration, workflow automation, and persistent retrieval systems.

**Day 13 — StudyBuddy AI Agent**

Built an n8n AI Agent using:

- Groq with `openai/gpt-oss-120b`.
- Simple Memory.
- Wikipedia tool.
- Calculator tool.

The agent was instructed to provide beginner-friendly explanations, use tools when appropriate, and finish explanations with a short understanding-check question.

**Day 14 — StudyBuddy v1.0: Production-Oriented RAG with NVIDIA NIMs**

Built two separate n8n workflows.

**Workflow 1: Document Ingestion**

`Form Trigger → Default Data Loader → Text Splitter → Gemini Embeddings → Qdrant`

- Accepts PDF uploads.
- Splits documents into chunks.
- Generates embeddings.
- Stores document vectors and filename metadata in Qdrant.

**Workflow 2: RAG Agent**

`Chat Trigger → AI Agent → NVIDIA Nemotron + Simple Memory + Qdrant Retrieval Tool`

- Accepts questions through a chat interface.
- Retrieves relevant document chunks from Qdrant.
- Generates answers using NVIDIA Nemotron.
- Uses source metadata to identify the uploaded documents.

**Day 14 configuration**

| Setting | Value |
|---|---|
| Chat model | `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning` |
| Embedding model | `models/gemini-embedding-2` |
| Embedding dimensions | 3072 |
| Vector database | Qdrant |
| Collection | `studybuddy_knowledge` |
| Chunk size | 1000 |
| Chunk overlap | 200 |
| Retrieval limit | 4 |
| Source metadata | `file_name` |

**Testing**

Tested three questions based on uploaded Python notes and one unrelated question.

- The three Python questions received answers with matching source citations.
- The unrelated question received the expected "I don't know" response.
- One limitation remained: the refusal still displayed an unrelated source citation.

This highlighted the importance of validating citation relevance, not just answer correctness.

---

## RAG Architecture

The final StudyBuddy implementation separates ingestion from retrieval and generation.

```mermaid
flowchart TD
    A[PDF Upload] --> B[Document Loader]
    B --> C[Text Splitter]
    C --> D[Gemini Embeddings]
    D --> E[(Qdrant Vector Database)]

    F[User Question] --> G[Chat Trigger]
    G --> H[AI Agent]
    H --> I[Qdrant Retrieval Tool]
    E --> I
    I --> J[Retrieved Context]
    J --> K[NVIDIA Nemotron]
    K --> L[Grounded Answer]
```

**Why separate the workflows?**

Document ingestion happens when documents are added or updated. Retrieval happens when a learner asks a question.

This avoids repeatedly processing and embedding the same documents for every question.

---

## Knowledge Base

The project uses Python learning materials, including:

- `Basic_Python_Introduction.pdf`
- `Basic_Python_Lists.pdf`
- `Python_functions.txt`

These documents support document retrieval, semantic search, and question-answering experiments.

---

## Repository Structure

The repository contains daily learning notes, application code, supporting documents, and exported n8n workflows.

```text
studybuddy-14days/
│
├── data/
│   └── Python learning documents
│
├── daily/
│   └── Day 01–14 learning notes
    └── images/
│       ├── day14_ingestion_workflow.png
│       └── day14_agent_workflow.png
│
├── src/
│   └── StudyBuddy Python application
│
├── n8n_workflows/
│   ├── day13_studybuddy_agent.json
│   ├── day14_ingestion_workflow.json
│   └── day14_rag_agent_workflow.json
│
└── README.md
```

---

### n8n workflows

1. Open your n8n instance.
2. Import the workflow JSON files from `n8n_workflows/`.
3. Configure your own Groq, NVIDIA, Gemini, and Qdrant credentials as required.
4. Select the appropriate Qdrant collection.
5. Execute the ingestion workflow to upload documents.
6. Open the RAG Agent workflow and test questions through its chat interface.


---

## Key Learnings

This challenge helped me understand several important AI engineering concepts:

1. **LLMs are only one component:** Building an AI application requires more than connecting a model to a prompt.
2. **Workflows and agents are different:** Fixed workflows follow predefined steps, while agents can select tools based on the task.
3. **Retrieval quality matters:** Relevant chunks are essential for grounded answers.
4. **Chunking affects retrieval:** Chunk size and overlap influence the information available to the model.
5. **Structured outputs improve consistency:** Pydantic helps validate the structure of generated responses.
6. **Memory has limitations:** Conversational memory does not guarantee that every earlier detail will be recalled.
7. **Citations need validation:** A correct answer with an unrelated citation is still a reliability problem.
8. **Testing is essential:** Unanswerable questions are just as important as answerable ones when evaluating RAG systems.

---

## Future Improvements

StudyBuddy v1.0 is a learning project, not a fully production-hardened service.

Potential improvements include:

- More robust source attribution and citation validation.
- Better handling of unanswerable questions.
- Duplicate detection and document update handling.
- Stable document and chunk IDs.
- Retrieval evaluation using a larger test dataset.
- Monitoring retrieval quality, latency, and model costs.
- Improved error handling and workflow reliability.

---

## Acknowledgements

A big thank you to **Indian Data Club and Codebasics** for organizing the 14 Days of AI Agents Challenge.

This challenge provided an opportunity to learn by building, experiment with different tools, troubleshoot real implementation issues, and gradually develop a complete AI application.

---

## Project Status

**StudyBuddy v1.0 — Completed**







