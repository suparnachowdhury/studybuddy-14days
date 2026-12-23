# Day 3: Groq vs Local Ollama

## Setup
- Large Groq model: openai/gpt-oss-120b
- Small Groq model: openai/gpt-oss-20b
- Local Ollama model: llama3.2:1b
- Temperature: 0.3
- Question: "Explain what an LLM is in 3 short lines."
- Three prompts: the same question with three system messages

## Results

| Prompt (role) | Model | Time (s) | Score (1-5) | Comment |
|---|---|---|---|---|
| Patient teacher | gpt-oss-120b | 0.41 | 5 | Clear and simple |
| Patient teacher | gpt-oss-20b | 0.26 | 4 | Good, but lines are long |
| Patient teacher | llama3.2:1b | 2.74 | 4 | Correct, less beginner-friendly |
| Strict examiner | gpt-oss-120b | 0.60 | 4 | Accurate, but not short |
| Strict examiner | gpt-oss-20b | 0.49 | 5 | Precise and compact |
| Strict examiner | llama3.2:1b | 0.93 | 1 | Refused to answer |
| Cricket friend | gpt-oss-120b | 0.57 | 5 | Clear analogies |
| Cricket friend | gpt-oss-20b | 0.41 | 4 | Good, one analogy is confusing |
| Cricket friend | llama3.2:1b | 5.13 | 2 | Overly elaborate |



## Observation
- Groq was faster than the local model on my setup.
- The large Groq model had the best average score.
- The small local model runs on my PC without an API key, but struggled with role instructions.

