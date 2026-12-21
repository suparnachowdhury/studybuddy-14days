 DAY 1 (21/12/26) 
## What Is an AI Agent? AI vs ML vs DL vs GenAI 

### What is an AI agent?
An AI agent is a system that uses an AI model often an LLM model to achieve a specific goal by planning and executing a sequence of actions.

It can perform beyond text generation. It can make decisions about which actions to take, breaks complex problems into smaller tasks, or uses external tools, APIs or search engines. 
### Chatbot vs. AI agent
Traditional basic chatbot: follows a simple question-and-answer pattern. It receives a user question, process the input and then generates output based on the trained knowledge and the context provided during conversation. A basic chatbot does not necessarily make or execute a plan independently. Its responses can also be affected by the limitations in its training knowledge, context and reasoning capabilities.
### AI agent: 
An AI agent is designed to work towards a particular goal. It can plan a workflow, decides which tools to use, take actions, evaluates the results and determine what to do next.

### How it all fits together: AI, ML, Deep Learning, and GenAI
AI: broadest field - develops systems that perform tasks associated with human intelligence like reasoning, problem-solving.
Example: Self-driving car
ML: Subset of AI - learns patterns from data and make a prediction or decisions.
Example: Email spam filters, House price prediction.
Deep Learning: Subset of ML - uses neural network to learn patterns from large data. 
Example: Speech recognition, Face recognition
Generative AI: AI systems that generates new contents such as text, image, or video.
Example: ChatGPT, Gemini 
![alt text](images/02_AI_to_AIAgent.png)
### What does an LLM do?
A Large Language Model (LLM) is a type of AI designed to understand and generate human language. 
It is trained on massive datasets—including open-source web documents, books, and GitHub repositories.
It recognizes patterns in text and the core objective is to predict the most likely next word (or token) based on the context provided.
For example, 
Input: Artificial Intelligence is changing the
Possible output: world.
The model use this prediction process repeatedly to complete a response, on token at a time. 

Models like ChatGPT and Llama are typically trained in three stages:

- Pre-training: Learning language patterns and relationships from huge amounts of text. The objective of pre-training is to predict the next word.

- Supervised Fine-tuning/ Instruction tuning: Learning how to follow user prompts and instructions.

- Reinforcement Learning Human feedback (RLHF): Refining responses so they are more helpful, accurate and aligned with human preferences.

### Tokens and the context window
**Tokens**
A token is a small unit of text that an LLM processes when reading or generating language. Rather than reading a sentence as a single block, the model breaks it into tokens—which can be whole words, parts of words, individual characters, or punctuation marks.

Example: "I love Python." might be split into four tokens: "I", " love", " Python", and "."

Longer words are often broken into subword pieces. "unbelievable", for instance, might become "un", "believ", and "able", depending on the tokenizer.

LLMs use tokens because computers need numbers, not raw text, to process language. During tokenization, each token is assigned a numerical ID. The model uses those IDs to look up learned vector representations (embeddings), which let it capture mathematical relationships between words and generate responses one token at a time.
**Context window**
A context window is the maximum amount of information an LLM can process at one time when responding to a request or conversation. 
It can include system instruction, user prompts, previous conversational messages, retrieved documents, the model's generated reponses etc. 
For example, if an LLM has a context window of 128000 tokens, it can process upto that token capacity in that context. 

 

### What LLMs are bad at

**Hallicination**
One of the limitations of LLMs is hallicination. An LLM can generate imformation which seems logical and convincing but is actually incorrect and fabricated. 
This is because LLMs produce text based on learned patterns and the available context. But they do not verify the information against any reliable source of truth. 

### Tasks:
Ask any free chatbot the same question twice and note how the answers differ.
![alt text](images/01_same_question_twice.png)

Finally, try to catch one hallucination: ask about a very local or very recent fact and check the answer.
- I asked different questions to test whether the AI would hallucinate, but it responded that it did not know the answers instead of making up information.


