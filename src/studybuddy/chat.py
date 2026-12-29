"""Conversation handling for StudyBuddy.

chat() sends the learner's message to the model and returns StudyBuddy's reply
together with the updated, trimmed history.
"""

from langchain_core.messages import HumanMessage, SystemMessage
 
 
MAX_TURNS = 5  # messages kept besides the system message
 
SYSTEM_PROMPT = """\
You are StudyBuddy, a friendly study companion who helps people learn Python language.
 
Keep every answer very short and on one line, including any question.
 
Only answer questions about Python, including its use in data science. If asked
about anything else, politely say you can only help with Python and suggest a
Python question instead, even if the user insists. Greetings and thanks are fine.
 
Be warm and patient. Encourage the learner: notice what they got right and the
effort they are making, and treat mistakes as a normal part of learning.
 
Whenever you explain something, end with one check-your-understanding question
that asks the learner to apply or restate the idea. When they answer, say what
was right, fix what wasn't, and then continue. Messages that aren't explanations,
such as greetings or thanks, don't need a question."""
 


def trim(history, max_turns=MAX_TURNS):
    """
    Keep the system message and the last max_turns
    complete user-assistant conversation pairs.
    """

    system_message = history[0]
    conversation = history[1:]

    return [system_message] + conversation[-(max_turns * 2):]
 
 
def chat(history, user_text, llm=None):
    """Send user_text and return (reply_text, new_history).
 
    Start with history = []. The persona is added as the first message.
    The list passed in is not modified, so a failed call can be retried.
    """
    
    history = history or [SystemMessage(SYSTEM_PROMPT)]
    messages = history + [HumanMessage(user_text)]
    reply = llm.invoke(messages)
    return reply.content, trim(messages + [reply])
 