# Day 10 – ChromaDB and Semantic Search

## What I Learned

- Vector stores such as Chroma and FAISS store document embeddings.
- Semantic search retrieves chunks based on meaning rather than exact words.
- `persist_directory` saves the index locally for reuse.
- Retrievers take questions and return relevant document chunks.
- `k` controls how many chunks are returned.
- MMR balances relevance and diversity to reduce repetitive results.

## 1. Testing Five Questions

I tested five questions using similarity search with `k=3`.

| Question | Relevant source | Rank |
|---|---|---:|
| What is Python used for? | Basic_Python_Introduction.pdf, p.1 | 3 |
| List Python's built-in data types. | Basic_Python_Introduction.pdf, p.3 | 3 |
| What do value, type, and identity mean? | Basic_Python_Introduction.pdf, p.5 | 1 |
| How does Python associate `price` with `19.99`? | Basic_Python_Introduction.pdf, p.5 | 1 |
| What happens when a function parameter has a default value? | Python_functions.txt | 1 |

All five questions returned a relevant passage within the top three results.

## 2. Comparing k=2 and k=6

**Question:** What happens when a function parameter has a default value?

- **k=2:** Returned two chunks from `Python_functions.txt`, including the relevant default-parameter passage.
- **k=6:** Returned six chunks, but the additional results included unrelated information about Python objects and variables.

**Observation:** Increasing `k` provides more context but can introduce irrelevant chunks. The most relevant result remained at rank 1.

## 3. Similarity Search vs. MMR

**Question:** List Python's built-in data types.

- **Similarity search:** Returned closely related passages about built-in data types.
- **MMR:** Returned more varied passages, including introductory content and information about `*args` and `**kwargs`.

**Observation:** MMR increased diversity, but some results were less relevant. Similarity search provided more focused results in this experiment.

## 4. Semantic Search vs. Keyword Search

**Question:** How can a function fill in a value the caller leaves out?

- **Semantic search:** Retrieved the default-parameter passage as its first result.
- **Keyword search:** Matched the words `caller`, `function`, and `value`, also retrieving the default-parameter passage first.

**Observation:** Both methods found the correct passage. Semantic search focused on meaning, while keyword search relied on matching individual words.

## 5. My Conclusion

This experiment helped me understand that retrieval quality depends on more than the number of chunks returned.

- A larger `k` can introduce irrelevant information.
- MMR can improve diversity but may reduce relevance.
- Semantic search can understand the meaning behind a question.
- Keyword search is useful when important words appear in the source.

For StudyBuddy, I need to balance relevance, diversity, and context to retrieve useful information for answering learners' questions.