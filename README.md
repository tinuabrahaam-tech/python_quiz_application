# Python Quiz Application

A beginner-friendly, console-based multiple-choice quiz built with
Python. Users answer questions, receive immediate feedback, and see
their final score and performance message.

## Features

-   Multiple-choice questions with four options each
-   Accepts answers without case sensitivity (for example, `b` or `B`)
-   Validates input and asks again if the choice is invalid
-   Gives immediate feedback after each answer
-   Calculates correct answers, incorrect answers, and percentage
-   Displays a performance message based on the final score
-   Allows the user to play again

## Requirements

-   Python 3.8 or later
-   No external packages are required

## Project Structure

``` text
python-quiz-application/
├── main.py
└── README.md
```

## How to Run

1.  Install Python 3.8 or later.
2.  Download or clone this repository.
3.  Open a terminal in the project folder.
4.  Run:

``` bash
python main.py
```

On some Windows installations, use:

``` bash
py main.py
```

## How to Play

1.  Enter your name when prompted.
2.  Read each question and its four options.
3.  Enter `A`, `B`, `C`, or `D`.
4.  View feedback after each answer.
5.  Check your final score and performance message.
6.  Choose whether to play again.

## Concepts Used

-   Variables and data types
-   Lists and dictionaries
-   `for` and `while` loops
-   Conditional statements (`if`, `elif`, `else`)
-   Functions
-   User input and input validation
-   Basic arithmetic and percentage calculation

## Customizing the Quiz

To add or edit questions, update the `QUESTIONS` list near the top of
`main.py`. Each question should follow this format:

``` python
{
    "question": "Your question here?",
    "options": ["A. Option 1", "B. Option 2", "C. Option 3", "D. Option 4"],
    "answer": "A"
}
```

Make sure the answer is one of `A`, `B`, `C`, or `D`.

## Future Improvements

-   Add difficulty levels (easy, medium, and hard)
-   Add a timer for each question
-   Save player scores to a file or database
-   Add a graphical interface using Tkinter
-   Randomize the question order

## License

This project is available for learning and personal use. Add a license
file if you want to specify formal reuse and distribution terms.
