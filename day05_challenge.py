import random

from studybuddy.llm import get_llm

from studybuddy.chains import make_flashcards, make_quiz


def main():
    # print("Flashcards:")
    # make_flashcards("Python lists", count=3, level="beginner")
    print("\nQuiz Questions:")
    make_quiz("Python lists", count=3, level="beginner")

if __name__ == "__main__":
    main()