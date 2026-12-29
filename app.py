import streamlit as st

from studybuddy.chains import build_chains, make_flashcards
from studybuddy.chat import chat
from studybuddy.llm import get_llm

st.set_page_config(page_title="StudyBuddy", layout="wide")

st.title("StudyBuddy")
st.markdown("**Your personal assistant for learning Python for data science**")
st.caption(
    "Chat with me or pick a topic in the sidebar for a quick explanation "
    "or flashcards. I only answer Python questions, including how to use "
    "Python for data science."
)

@st.cache_resource
def load_llm():
    return get_llm()


llm = load_llm()
_, study_chain = build_chains(llm)


def is_python_topic(topic):
    """Ask the model whether a sidebar topic is about Python."""
    answer = llm.invoke(
        "Is this topic related to Python programming, including its use in "
        f"data science? Answer only yes or no.\nTopic: {topic}"
    )
    return answer.content.strip().lower().startswith("yes")

ACRONYMS = {"ai": "AI", "ml": "ML", "api": "API", "csv": "CSV", "llm": "LLM", "sql": "SQL"}


def format_topic(text):
    """Capitalize the first letter and write known abbreviations properly."""
    words = [ACRONYMS.get(word.lower(), word) for word in text.split()]
    title = " ".join(words)
    return title[:1].upper() + title[1:]


def new_chat():
    """Clear the conversation, the sidebar result and the topic box."""
    st.session_state.messages = []
    st.session_state.history = []
    st.session_state.pop("result", None)
    st.session_state.topic = ""


# Initialize conversation state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "history" not in st.session_state:
    st.session_state.history = []

# Sidebar: topic, level, buttons
topic = st.sidebar.text_input(
    "Topic", placeholder="e.g. Python lists", key="topic"
).strip()
level = st.sidebar.radio("Level", ["Beginner", "Intermediate"])
col1, col2 = st.sidebar.columns(2)
explain_clicked = col1.button("Explain", type="primary", use_container_width=True)
cards_clicked = col2.button("Flashcards", use_container_width=True)

st.sidebar.divider()
st.sidebar.button("New chat", on_click=new_chat, use_container_width=True)

if explain_clicked or cards_clicked:
    st.session_state.pop("result", None)  # only one result at a time
    if not topic:
        st.warning("Please write a topic first.")
    else:
        inputs = {"level": level.lower(), "topic": topic}
        try:
            with st.spinner("Preparing your study material"):
                if not is_python_topic(topic):
                    st.warning("I can only help with Python-related topics.")
                elif explain_clicked:
                    st.session_state.result = (
                        "explain", topic, study_chain.invoke(inputs)
                    )
                else:
                    cards = make_flashcards(topic, count=3, level=level.lower())
                    st.session_state.result = ("cards", topic, cards)
        except Exception as e:
            st.error(f"Sorry, something went wrong: {e}")

if "result" in st.session_state:
    kind, result_topic, data = st.session_state.result

    if kind == "explain":
        st.subheader(format_topic(result_topic))
        st.markdown(data["explanation"])
        st.markdown("**Key takeaways**")
        st.markdown(data["revision_points"])
    else:
        st.subheader(f"Flashcards: {format_topic(result_topic)}")
        for card in data:
            with st.expander(card.question):
                st.markdown(card.answer)

# Display previous conversation
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask me anything about Python"):
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            with st.spinner("StudyBuddy is thinking"):
                reply, new_history = chat(st.session_state.history, prompt, llm)
        except Exception as e:
            st.error(f"Sorry, something went wrong: {e}")
        else:
            st.markdown(reply)
            st.session_state.history = new_history
            st.session_state.messages.append(
                {"role": "assistant", "content": reply}
            )