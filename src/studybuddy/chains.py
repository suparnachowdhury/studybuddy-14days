import random
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import (
    Runnable,
    RunnableLambda,
    RunnablePassthrough,
)
from langchain_core.language_models import BaseChatModel

from studybuddy.llm import get_llm


# --------------------------------------------------
# 1. Configuration
# --------------------------------------------------

STUDY_SUBJECT = "Python for Data Science"

LEVEL = {
    "beginner": (
        "Use simple everyday English. Assume the learner is new to "
        "Python and programming. Explain unfamiliar terms clearly. "
        "Use a simple Python example where helpful. Avoid unnecessary jargon."        
    ),
    "intermediate": (
        "Assume the learner understands Python fundamentals, including "
        "variables, data types, loops, functions, and basic data structures. "
        "Use appropriate technical terminology. Explain how the concept "
        "works and why it is useful in data science. Include a practical "
        "Python example where helpful."
    ),
}


# --------------------------------------------------
# 2. Prompt templates
# --------------------------------------------------

EXPLAIN_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
            You are StudyBuddy, a friendly and knowledgeable Python
            for Data Science tutor.

            Explain the topic to a {level} learner in under 50 words.

            {style}

            Focus only on the selected learning level.
            Keep the explanation accurate, structured, and easy to follow.
            """
        ),
        (
            "human",
            "Explain {topic} in the context of Python for Data Science."
        ),
    ]
).partial(subject=STUDY_SUBJECT)


REVISION_PROMPT = ChatPromptTemplate.from_template(
    """
    Create exactly 3 short revision points from the explanation below.

    Requirements:
    - Use only information from the explanation.
    - Keep each point to one sentence.
    - Highlight the most important concepts.
    - Use clear and simple language.
    - Do not introduce new information.
    - Do not include an introduction.

    Explanation:
    {explanation}
    """
)


# --------------------------------------------------
# 3. Helper function
# --------------------------------------------------

def get_level_style(inputs: dict) -> str:
    """Return instructions for the selected learning level."""

    level = inputs["level"].strip().lower()

    if level not in LEVEL:
        raise ValueError(
            f"Invalid level: {level}. "
            f"Choose from: {', '.join(LEVEL.keys())}."
        )

    return LEVEL[level]


# --------------------------------------------------
# 4. Build chains
# --------------------------------------------------

def build_chains(
    llm: BaseChatModel | None = None,
) -> tuple[Runnable, Runnable, Runnable]:

    if llm is None:
        llm = get_llm()

    parser = StrOutputParser()

    # Chain 1: Explain a Python for Data Science topic
    explain_chain = (
        RunnablePassthrough.assign(
            style=RunnableLambda(get_level_style)
        )
        | EXPLAIN_PROMPT
        | llm
        | parser
    )

    # Chain 2: Generate revision points
    revision_chain = REVISION_PROMPT | llm | parser

    # Combined workflow
    study_chain = (
        RunnablePassthrough.assign(
            explanation=explain_chain
        )
        | RunnablePassthrough.assign(
            revision_points=revision_chain
        )
    )

    return explain_chain, study_chain




# -----------------------------------
# Day 5 Challenge: Flashcards and Quiz Questions
# -----------------------------------

from studybuddy.schemas import FlashcardSet, QuizQuestionSet, check_answer


# --------------------------------------------------
# 2. Flashcard 
# --------------------------------------------------

FLASHCARD_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
            You are StudyBuddy, a friendly and knowledgeable
            Python for Data Science tutor.
            Create exactly {count} flashcards about the given topic.
            The flashcards should be appropriate for a {level} learner.
            {style}

            Each flashcard must contain:
            - A short question.
            - A concise, accurate answer.
            Focus only on the selected learning level.
            """
        ),
        (
            "human",
            "Create flashcards about {topic} in the context of {subject}."
        ),
    ]
).partial(subject=STUDY_SUBJECT)

flashcard_chain = (
    RunnablePassthrough.assign(
        style=RunnableLambda(get_level_style)
    )
    | FLASHCARD_PROMPT
    | get_llm().with_structured_output(FlashcardSet)
)

def make_flashcards(topic, count=5, level="beginner"):
    
    result = flashcard_chain.invoke({
        "topic": topic,
        "count": count,
        "level": level
    })

    return result.cards  


QUIZ_PROMPT = ChatPromptTemplate.from_messages(
    [ ("system",
     """
             You are StudyBuddy, a friendly and knowledgeable
            Python for Data Science tutor.
            Create exactly {count} multiple-choice questions about the given topic.
            The flashcards should be appropriate for a {level} learner.
            {style}
                  
             Each question must have:
             - Exactly four answer options.
             - Exactly one correct answer.
             - A correct answer index between 0 and 3.
             - A clear explanation of the correct answer.
     
             The correct_answer index must refer to the position
             of the correct option in the options list.
             """)
             ,
        (
            "human",
            "Create flashcards about {topic} in the context of {subject}."
        ),
        ]
).partial(subject=STUDY_SUBJECT)

quiz_chain = (
    RunnablePassthrough.assign(
        style=RunnableLambda(get_level_style)
    )
    | QUIZ_PROMPT
    | get_llm().with_structured_output(QuizQuestionSet)
)

def shuffle_options(question):
    correct_option = question.options[question.correct_answer]
    random.shuffle(question.options)
    question.correct_answer = question.options.index(correct_option)
    return question


def make_quiz(topic, count=5, level="beginner"):
    result = quiz_chain.invoke({
        "topic": topic,
        "count": count,
        "level": level
    })

    print(f"\nTopic: {result.topic}")
    print("=" * 50)

    for i, question in enumerate(result.questions, start=1):

        # Randomize answer positions
        shuffle_options(question)

        print(f"\nQuestion {i}: {question.question}")

        # Display options
        labels = ["A", "B", "C", "D"]

        for label, option in zip(labels, question.options):
            print(f"{label}. {option}")

        # Check user's answer
        check_answer(question)

        print("-" * 50)





# -----------------------------------
# Day 8 Challenge: Summarization
# -----------------------------------

MAX_CHARS = 8000

SUMMARIZE_PROMPT = ChatPromptTemplate.from_template("""\
You are StudyBuddy, a friendly and knowledgeable Python for Data Science tutor.

Summarise the documents below in 5 bullet points.
Keep each bullet to one or two sentences.

Learner level instructions:
{level_style}

Use only the facts in the documents. You may add simple code examples
to illustrate them.

Documents:
{context}
""")


def stuff_summarize(documents, level="beginner", max_chars=MAX_CHARS):
    """Summarise a list of documents for the chosen learner level."""

    context = "\n\n".join(doc.page_content for doc in documents)
    summarize_chain = SUMMARIZE_PROMPT | get_llm() | StrOutputParser()

    return summarize_chain.invoke({
        "level_style": get_level_style({"level": level}),
        "context": context[:max_chars],
    })





# Map prompt: summarize each document
map_prompt = ChatPromptTemplate.from_template("""
Summarise the document below in up to 5 bullet points.
Keep each bullet to one or two sentences.
Use only information from the document.

Learner level instructions:
{level_style}

Document:
{context}
""")

# Reduce prompt: combine individual summaries
reduce_prompt = ChatPromptTemplate.from_template("""
Combine the following summaries into one clear,
well-organized final summary.

Learner level instructions:
{level_style}

Summaries:
{context}
""")

# Create chains
map_chain = map_prompt | get_llm() | StrOutputParser()
reduce_chain = reduce_prompt | get_llm() | StrOutputParser()


def map_reduce_summarize(documents, level="beginner"):
    level_style = get_level_style({"level": level})

    # MAP: summarise each document
    summaries = map_chain.batch(
        [{"level_style": level_style, "context": doc.page_content}
         for doc in documents],
        config={"max_concurrency": 2},
    )

    # REDUCE: combine the summaries
    return reduce_chain.invoke({
        "level_style": level_style,
        "context": "\n\n".join(summaries),
    })


