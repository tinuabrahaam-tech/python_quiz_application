"""
Python Quiz Application
A simple console-based multiple-choice quiz.
"""

QUESTIONS = [
    {
        "question": "What is the correct file extension for Python?",
        "options": ["A. .java", "B. .py", "C. .html", "D. .sql"],
        "answer": "B",
    },
    {
        "question": "Which data type is mutable in Python?",
        "options": ["A. Tuple", "B. String", "C. List", "D. Integer"],
        "answer": "C",
    },
    {
        "question": "Which keyword is used to define a function?",
        "options": ["A. function", "B. define", "C. fun", "D. def"],
        "answer": "D",
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["A. #", "B. //", "C. <!--", "D. **"],
        "answer": "A",
    },
    {
        "question": "Which method adds an element to the end of a list?",
        "options": ["A. add()", "B. append()", "C. push()", "D. extend_one()"],
        "answer": "B",
    },
]


def ask_question(question_data, question_number):
    """Display one question and return whether the user's answer is correct."""
    print(f"\nQuestion {question_number}: {question_data['question']}")

    for option in question_data["options"]:
        print(option)

    while True:
        answer = input("Your answer (A/B/C/D): ").strip().upper()
        if answer in {"A", "B", "C", "D"}:
            break
        print("Invalid choice. Please enter A, B, C, or D.")

    if answer == question_data["answer"]:
        print("Correct!")
        return True

    print(f"Incorrect. The correct answer is {question_data['answer']}.")
    return False


def run_quiz():
    """Run the quiz and display the user's result."""
    print("\n========== PYTHON QUIZ APPLICATION ==========")
    name = input("Enter your name: ").strip()
    if not name:
        name = "Guest"

    score = 0
    for number, question in enumerate(QUESTIONS, start=1):
        if ask_question(question, number):
            score += 1

    total = len(QUESTIONS)
    incorrect = total - score
    percentage = (score / total) * 100

    print("\n================ QUIZ RESULT ================")
    print(f"Name: {name}")
    print(f"Total questions: {total}")
    print(f"Correct answers: {score}")
    print(f"Incorrect answers: {incorrect}")
    print(f"Final score: {percentage:.1f}%")

    if percentage >= 80:
        print("Performance: Excellent!")
    elif percentage >= 50:
        print("Performance: Good job. Keep practicing!")
    else:
        print("Performance: Keep practicing. You can improve!")

    print("=============================================")


def main():
    """Offer the option to play again."""
    while True:
        run_quiz()
        play_again = input("\nWould you like to play again? (yes/no): ").strip().lower()
        if play_again not in {"yes", "y"}:
            print("Thank you for playing!")
            break


if __name__ == "__main__":
    main()
