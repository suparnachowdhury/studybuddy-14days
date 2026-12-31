import streamlit as st

from studybuddy.chains import build_chains, make_flashcards
from studybuddy.chat import chat
from studybuddy.llm import get_llm

st.set_page_config(page_title="StudyBuddy", layout="wide")

st.markdown(
    """
        <style>
   
    [data-testid="stMainBlockContainer"] {
        max-width: 100%;
        padding: 3.5rem 1rem 1rem;
    }
    .st-key-header_box {
            background: #E4E7EF;
            border-left: 6px solid #C9384A;
            border-radius: 12px;
            padding: 1.2rem 1.5rem;
            
        }
    
    .st-key-header_box * { color: #262730; }
    .st-key-header_box h1 {
        font-size: 1.7rem;
        padding: 0;
    }
    .st-key-header_box p {
        font-size: 0.9rem;
        margin: 0;
    }
    .st-key-chat_box {
        background: #F8F9FC;
        border-top: 3px solid #C9384A;
        border-radius: 0;
        padding: 0.8rem 1.2rem;
        margin-top: 1rem;
    }
    .st-key-chat_box [data-testid="stChatInput"] > div {
        border-radius: 0;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

with st.container(key="header_box"):
    st.title("StudyBuddy")
    st.markdown("**Your personal assistant for learning Python for data science**")
    st.markdown(
        "Chat with me or pick a topic in the sidebar for a quick explanation "
        "or flashcards. I only answer Python questions, including how to use "
        "Python for data science."
    )

@st.cache_resource
def load_llm():
    return get_llm()


@st.cache_resource
def load_study_chain():
    llm = load_llm()
    _, study_chain = build_chains(llm)
    return study_chain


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

def ask_notes():
    """Answer questions from my notes."""
    import re

    

    help_text = (
        "I can answer questions about Python basics and functions from your "
        "study notes, and tell you the file and page I used. Try asking: "
        "*What happens when a parameter has a default value?*"
    )
    overview = re.compile(
        r"what('s|’s| is| are)? (in|inside) (the |my |these )?(notes|documents|files)"
        r"|what (do|does) (the |my |these )?notes (contain|cover)"
        r"|what can (you|i) (do|ask|help)"
        r"|(summari[sz]e|list|show)( me)?( all)?( of)?( the| my| these)? (notes|documents|files)",
        re.IGNORECASE,
    )

    st.subheader("Ask my notes")
    st.sidebar.button(
        "Clear notes chat",
        on_click=lambda: st.session_state.pop("notes", None),
        use_container_width=True,
    )
    notes = st.session_state.setdefault("notes", [])

    question = st.chat_input("Ask about your notes")

    if question:
        st.write("Question received:", question)

        try:
            with st.spinner("Loading RAG and reading your notes..."):
                from studybuddy.rag import rag_chain

                result = rag_chain.invoke(question)

            answer = result["answer"]

            notes.append(
                (question, answer.split("Sources:")[0].strip(), [])
            )

        except Exception as e:
            st.error(f"RAG error: {e}")
            st.exception(e)

        st.rerun()

    for question, answer, sources in notes:
        st.chat_message("user").markdown(question)
        with st.chat_message("assistant"):
            st.markdown(answer)
            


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


# Ask my notes
mode = st.sidebar.radio("Mode", ["Tutor", "Ask my notes"])

if mode == "Ask my notes":
    ask_notes()
    st.stop()

# Initialize tutor components only in Tutor mode
llm = load_llm()
study_chain = load_study_chain()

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

    with st.container(border=True):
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

with st.container(key="chat_box"):
    st.subheader("💬 Chat with StudyBuddy")
    history_area = st.container()
    prompt = st.chat_input("Ask me anything about Python")

with history_area:
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt:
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