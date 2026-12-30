# Day 9: Document Chunking and Embeddings

Today I learned how to split documents into smaller chunks, convert text into embeddings, and compare sentence meanings using cosine similarity.

## Core Concepts

- **Document chunking:** Splits large documents into smaller pieces, making information easier to retrieve and fit into an LLM prompt.
- **RecursiveCharacterTextSplitter:** Splits text using preferred separators, such as paragraphs, line breaks, spaces, and characters.
- **Chunk size and overlap:** Chunk size controls the approximate length of each piece. Overlap preserves some context between consecutive chunks. A useful starting point is 1,000 characters with 200 characters of overlap.
- **Embeddings:** Numerical vectors that represent the semantic meaning of text.
- **Cosine similarity:** Measures how similar two embedding vectors are. Higher scores generally indicate more similar meanings.
- **Local Hugging Face embeddings:** Allow us to generate embeddings on our laptop without using a paid embedding API.

## Challenge 1: Experiment with Chunk Sizes

| Chunk size | Number of chunks |
| :---: | :---: |
| 300 | 53 |
| 1,000 | 15 |
| 2,000 | 7 |

### Observations
- Smaller chunks produced more pieces.
- Larger chunks produced fewer pieces but contained more text.
- The first chunk excerpts started in the middle of words or sentences, showing that chunk boundaries do not always align perfectly with sentence boundaries.

### My Chosen Chunk Size

I chose **1,000 characters with 200 characters of overlap** as my starting configuration.

**Reason:**

- 300 characters produced 53 chunks, creating many small pieces of text.
- 1,000 characters produced 15 chunks, providing a balance between chunk size and the number of chunks.
- 2,000 characters produced only 7 chunks, but each chunk contained more information, which could make retrieval less focused.

I selected 1,000 characters because it offers a practical balance between preserving context and retrieving relevant information.

I will use this as my initial configuration and adjust it later based on retrieval quality and testing with real questions.

## Challenge 2: Sentence Similarity

I embedded six sentences: four about Python and two unrelated sentences about a dog and rain. I calculated cosine similarity for every unique pair.

### Cosine Similarity Results

I generated embeddings for six sentences and calculated the cosine similarity for all 15 unique pairs.

| Sentence pair | Similarity |
|---|---:|
| Python lists are mutable and ordered ↔ Python lists preserve item order and can be modified in place | 0.7918 |
| Python uses indentation instead of curly braces.  <-->  Lists in Python are mutable and ordered. | 0.4602 |
| Python uses indentation instead of curly braces.  <-->  Python lists preserve item order and can be modified in place. | 0.3999 |
| Python lists (second description) ↔ Python functions | 0.2023 |
| Python lists ↔ Python functions | 0.1581 |
| Python indentation ↔ Python functions | 0.1306 |
| The dog chased its tail.  <-->  Rain tapped against the window. | 0.0850 |
| Python uses indentation instead of curly braces.  <-->  Rain tapped against the window. | 0.0729 |
| Python lists ↔ Rain | 0.0100 |
| Dog ↔ Python indentation | -0.0119 |
| Rain ↔ Python lists (second description) | -0.0218 |
| Rain ↔ Python functions | -0.0424 |
| Dog ↔ Python lists | -0.0577 |
| Dog ↔ Python lists (second description) | -0.0590 |
| Dog ↔ Python functions | -0.0960 |

### One Surprising Observation

I expected the two Python sentences about indentation and functions to have a higher similarity because both describe Python programming concepts.

However, their similarity score was only **0.1306**.

This was interesting because both sentences belong to the same topic, but they describe different concepts. The embedding model appears to capture more than just the general topic; it also considers semantic meaning.


### Highest Similarity Scores

| Sentence pair | Similarity |
| :--- | :---: |
| Python lists are mutable and ordered ↔ Python lists preserve item order and can be modified in place | 0.7918 |
| Python indentation ↔ Python lists | 0.4602 |
| Python indentation ↔ Python lists (second description) | 0.3999 |

The two sentences describing Python lists received the highest score because they express nearly the same idea.

Negative or low scores generally indicate less semantic similarity. These values depend on the embedding model and are not universal thresholds.


**Connection to RAG:** We split documents into chunks, convert each chunk into an embedding, and compare those embeddings with a user's query to retrieve relevant information for the LLM.