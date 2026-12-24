from langchain_core.language_models import BaseChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import Runnable

EXPLAIN_PROMPT = ChatPromptTemplate.from_messages(
    [
        ("system", "You explain topics to a {level} learner in under 120 words."),
        ("human", "Explain {topic}."),
    ]
)

POINTS_PROMPT = ChatPromptTemplate.from_template(
    "Turn this into 3 short revision bullet points:\n\n{text}"
)


def build_chains(llm: BaseChatModel) -> tuple[Runnable, Runnable]:
    """Return (explain_chain, study_chain). Both take 'level' and 'topic'."""
    parser = StrOutputParser()
    explain_chain = EXPLAIN_PROMPT | llm | parser
    # The explanation becomes the {text} input of the second prompt.
    study_chain = {"text": explain_chain} | POINTS_PROMPT | llm | parser
    return explain_chain, study_chain