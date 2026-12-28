from pydantic import BaseModel, Field

class Flashcard(BaseModel):
    question: str = Field(description="A short question")
    answer: str = Field(description="A one-line answer")

class FlashcardSet(BaseModel):
    topic: str
    cards: list[Flashcard]

class QuizQuestion(BaseModel):
    question: str = Field(description="A short question")

    options: list[str] = Field(
        description="Exactly four possible answer options"
    )

    correct_answer: int = Field(
        description="Zero-based index of the correct answer",
        ge=0,
        le=3
    )

    explanation: str = Field(
        description="An explanation of the correct answer, "
                     "without mentioning option letters or positions"
    )


class QuizQuestionSet(BaseModel):
    topic: str
    questions: list[QuizQuestion]


def check_answer(question):

    labels = ["A", "B", "C", "D"]

    while True:
        user_answer = input("\nYour answer (A/B/C/D): ").strip().upper()

        if user_answer in labels:
            break

        print("Invalid choice. Please enter A, B, C, or D.")

    user_index = labels.index(user_answer)

    if user_index == question.correct_answer:
        print("\nCorrect! Well done.")
    else:
        correct_label = labels[question.correct_answer]
        correct_option = question.options[question.correct_answer]

        print("\nIncorrect!")
        print(f"The correct answer is {correct_label}. {correct_option}")

    print("Explanation:", question.explanation)