# Day 8: Document Loaders and Summarisation

Today I learned how to load documents from different sources with LangChain and summarise them using **Stuff** and **Map-Reduce**.

## Core Concepts

- **LangChain Document:** Stores extracted text in `page_content` and details such as the source and page number in `metadata`.
- **Document loaders:** Extract content from sources such as PDFs, web pages and text files, returning LangChain `Document` objects.
- **Context window:** The amount of information an LLM can process in one request. Larger inputs can use more tokens and increase API costs.
- **Stuff:** Combines all document content into one prompt. Best suited to smaller inputs that fit within the context window.
- **Map-Reduce:** Summarises individual documents or sections, then combines those summaries into a final summary. Useful for larger inputs.

## Challenge: Loading and Summarising Documents

I organised the project into three modules:

- `loaders.py` — `load_pdf()`, `load_webpage()` and `load_txt()`
- `chains.py` — `stuff_summarize()` and `map_reduce_summarize()`
- `day08_challenge.py` — loads documents, runs the summaries and measures execution time

### 1. Loading Documents

| Source | Input | Documents |
| --- | --- | ---: |
| PDF | `Basic_Python_Introduction.pdf` | 5 |
| Web page | Python Wikipedia article | 1 |
| Text file | `Python_functions.txt` | 1 |
| **Total** | | **10** |

The PDF loader returned one `Document` per page. The web page and text file each returned one document. I also created `inspect_documents()` to display document counts and metadata.

### 2. Summarisation Results

**Stuff — Python Wikipedia article**

The summary covered Python's purpose, readability, versions and applications in education, science and engineering.

**Execution time: 49.00 seconds**

**Map-Reduce — Python introduction PDF**

The method summarised the eight pages individually and combined those summaries. The final summary covered Python setup, a first program, variables, data types, comments and objects.

**Execution time: 127.07 seconds**

### 3. Comparison

| | Stuff | Map-Reduce |
| --- | --- | --- |
| Input | Web page | 8-page PDF |
| Approach | One combined prompt | Page summaries, then a final summary |
| Result | Broad overview of Python | More detailed beginner topics |
| Time | 49.00 s | 127.07 s |

In this experiment, Stuff was **78.07 seconds faster**. Map-Reduce took about **2.59 times as long**, partly because it required multiple LLM calls: one for each page and another to combine the summaries.

The two methods processed different sources, so this is not a controlled speed comparison. Input length and content also affect execution time.

## What I Learned

- Load PDF, web page and text files as LangChain Documents.
- Inspect document counts and metadata.
- Understand how context-window limits affect document processing.
- Use Stuff for smaller inputs and Map-Reduce for larger collections.
- Measure execution time with Python's `perf_counter()`.

**My takeaway:** Stuff is simple and efficient when the content fits in one prompt. Map-Reduce is useful for larger collections that need to be processed in smaller sections.


