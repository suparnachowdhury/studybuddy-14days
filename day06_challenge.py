from studybuddy.chat import chat
from studybuddy.llm import get_llm

llm = get_llm()

def main():
    history = []
    while True:
        text = input("You: ")
        if text.lower() in {"quit", "exit"}:
            break
        reply, history = chat(history, text, llm)
        print("StudyBuddy:", reply)

if __name__ == "__main__":
    main()