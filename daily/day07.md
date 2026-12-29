# Day 7: Mini Project — Building StudyBuddy with Streamlit

Today, I took another step toward building a practical AI application by turning my **StudyBuddy** Python learning assistant into a web app using Streamlit.

The goal was to bring the features I had been developing into one simple interface where learners can ask Python questions, request explanations, and generate flashcards.

## What I built

StudyBuddy includes three main features:

- **Chat:** Ask Python-related questions and continue a conversation with the AI assistant.
- **Explain:** Enter a Python topic and use `study_chain` to generate an explanation.
- **Flashcards:** Enter a topic and use `make_flashcards` to generate study cards, displayed in expandable sections.

I also added a sidebar with a text input and separate buttons for Explain and Flashcards.

## Key concepts I learned

- **Streamlit:** Build interactive web applications using Python without writing HTML, CSS, or JavaScript.
- **Chat elements:** Use `st.chat_input` to collect user messages and `st.chat_message` to display conversations.
- **Session state:** Use `st.session_state` to preserve information across Streamlit reruns.
- **Sidebar:** Use `st.sidebar` to organize inputs and application controls.
- **API key security:** Keep API keys outside the application code using environment variables or Streamlit secrets.
- **Managing conversation history**

### Understanding conversation history

One of the most interesting parts of this project was understanding how Streamlit manages application data.

Streamlit reruns the script whenever a user interacts with the application. Without session state, variables would be initialized again during each rerun.

I used:

```python
if "history" not in st.session_state:
    st.session_state.history = []
```

This initializes the conversation history only when it does not already exist.

I also learned that the messages displayed in the chat interface and the conversation history sent to the LLM serve different purposes:

- `st.session_state.messages` stores messages displayed on the screen.
- `st.session_state.history` maintains the conversation context sent to the language model.

Understanding this distinction helped me manage the chat interface and LLM conversation history more effectively.

I also corrected a history-update issue where the updated history needed to replace the previous value rather than being appended to itself.

## Testing my StudyBuddy app

I launched the application from the terminal:

```bash
streamlit run day07_challenge.py
```

The application opened successfully in my browser. I tested its three main features.

### 1. Chat

I entered a Python-related question in the chat box. StudyBuddy processed the question and returned an AI-generated response.

The chat interface also maintains conversation context using the history from my previous project.

### 2. Explain

I entered a Python topic in the sidebar and clicked the Explain button.

The application used `study_chain` to generate an explanation of the selected topic.

### 3. Flashcards

I entered a topic and clicked the Flashcards button.

StudyBuddy generated three flashcards and displayed each one inside an expandable section. This made it easier to review questions and reveal their answers without displaying everything at once.

## StudyBuddy App — Final Output

Here is a screenshot of my completed StudyBuddy Streamlit application:

![StudyBuddy Streamlit App](daily/image/day07_Studybuddy_app.png)
