# Day 6: Building Conversation Memory for StudyBuddy

Today I learned how to make an LLM-powered chatbot remember previous messages during a conversation. I implemented conversation history and a trimming rule in my StudyBuddy project.

## What I Learned

- **LLMs are stateless:** Every model call is independent. An LLM does not automatically remember previous conversations.
- **Chat history:** We maintain a list of messages and send the relevant conversation history to the LLM with every new user message. This gives the model the context it needs to respond coherently.
- **Why history gets expensive:** Longer conversations contain more tokens, which can increase response time and API usage. Eventually, the conversation may exceed the model's context window.
- **Conversation trimming:** Keep the system message containing the assistant's persona and only the most recent conversation messages. This helps control token usage while retaining recent context.

## What I Built Today

I created `studybuddy/chat.py` with two main functions:

- `chat(history, user_text, llm=None)`: Sends the learner's message to the LLM and returns the AI response along with the updated conversation history.
- `trim(history, max_messages=MAX_MESSAGES)`: Preserves the system message and keeps only the latest four conversation messages.

I also added StudyBuddy's persona as a system prompt. StudyBuddy is designed to be friendly, patient, and encouraging. It explains concepts simply and asks a short check-your-understanding question at the end of explanations.

## Key Takeaway

An LLM does not remember previous messages by itself. We create the experience of conversational memory by maintaining chat history and sending relevant messages with every model call.

## Today's Project Improvement

StudyBuddy can now maintain conversational context while keeping its message history under control.
