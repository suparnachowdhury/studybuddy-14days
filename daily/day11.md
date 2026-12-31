# Day 11 – Build a RAG Chatbot With Sources

## StudyBuddy v0.2

### What I Learned

- **Closed-book vs. open-book:** A plain LLM answers from its training knowledge, while RAG allows it to retrieve and read relevant information from my notes before answering.
- **RAG in three steps:**
  1. Retrieve relevant document chunks.
  2. Augment the prompt with the retrieved context.
  3. Generate an answer using that context.
- **Grounding:** Instruct the model to answer only using the retrieved context.
- **Source attribution:** Include the source filename and page number so learners can verify the answer.
- **Handling unknown questions:** If the notes do not contain the answer, the model should say, "I don't know from these notes."

### Implementation

Built `rag_chain` using the starter code and integrated it into StudyBuddy.

The RAG pipeline retrieves relevant chunks from the knowledge base, adds them to the prompt, and generates a grounded answer.

### Testing RAG Retrieval and Grounding

I tested the RAG pipeline with seven questions:

- Five questions that could be answered using my documents.
- Two questions that were outside the scope of my notes.

#### Test Results

| # | Question | Expected behaviour | Result |
|---|---|---|---|
| 1 | Who created Python and when was it first released? | Answer with source | PASS |
| 2 | What happens if you add a string to an integer? | Answer with source | PASS |
| 3 | What do value, type, and identity mean in Python? | Answer with sources | PASS |
| 4 | How does Python associate the variable name `price` with the object `19.99`? | Answer with source | PASS |
| 5 | What happens when a function parameter has a default value? | Answer with source | PASS |
| 6 | What is a transformer in deep learning? | Say "I don't know" | PASS |
| 7 | What is Apple's current stock price? | Say "I don't know" | PASS |

### Sample Output

**Question:** Who created Python and when was it first released?

**Answer:**

Python was created by Guido van Rossum and was first released in 1991.

**Source:** `Basic_Python_Introduction.pdf`, page 1.

**Question:** What is a transformer in deep learning?

**Answer:**

I don't know from these notes.

### Final Test Results

- Total questions: 7
- Passed: 7
- Failed: 0
- Answerable questions: 5/5
- Unanswerable questions correctly rejected: 2/2

**Overall result: 7/7 passed (100%).**

### What I Built: StudyBuddy v0.2

Added an **Ask my notes** mode to the Streamlit application.

The app now supports:

- Tutor mode for learning Python.
- Explain mode for topic-based explanations.
- Flashcards for revision.
- Chat with StudyBuddy.
- Ask my notes for document-based questions using RAG.

The notes interface retrieves relevant information and generates answers grounded in the uploaded documents.

![StudyBuddy RAG Chatbot](./daily/images/day11.png)

**StudyBuddy v0.2: From a general Python tutor to a RAG based document-grounded learning assistant.**