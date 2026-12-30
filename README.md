# DecodeLabs — Python Practice Projects

Four small command-line applications built to practise the fundamentals of Python. Each script is standalone and uses only the Python standard library.

## Project overview

| Project | What it does | Concepts |
| --- | --- | --- |
| [To-Do List](todo_list.py) | Add and view tasks through an interactive menu | Lists, loops, input validation |
| [Expense Tracker](expense_tracker.py) | Enter amounts, display a running total, and print the total when you type `done` | Numeric input, error handling, accumulation |
| [Quiz Game](quiz_game.py) | Choose five random questions, offer hints and track the score | Dictionaries, lists, string handling, randomisation |
| [Password Generator](password_generator.py) | Generate a password of a user-selected length with lower/uppercase letters, digits and punctuation | Input validation, character sets, `secrets.choice` |

## Getting started

Requirements: Python 3.6+ and a terminal. No third-party packages are needed.

```bash
git clone https://github.com/davidsk-tech/decodelabs_tasks.git
cd decodelabs_tasks
python todo_list.py
```

Run any of the other scripts independently:

```bash
python expense_tracker.py
python quiz_game.py
python password_generator.py
```

On systems where Python 3 is invoked with `python3`, use that command instead.

## Try the projects

- To-Do: choose **1**, enter a task, choose **2** to see it, and **3** to quit.
- Expense tracker: enter `12.50`, `7.50`, then `done`. The total should be `20.00`.
- Quiz: answer five randomly selected questions; enter `hint` to see a clue.
- Password generator: choose a length of at least eight and check the output length and character groups.

## Scope and next steps

These are educational CLI exercises. The task and expense data are kept in memory for the current run. The password exercise uses `secrets.choice` to choose characters and a normal random shuffle, so it is not presented as a production-grade security tool.

Potential improvements include separating business logic from user input, adding unit tests, persisting records safely, and using a cryptographically secure shuffle throughout the password generator.

Created for DecodeLabs coding practice by [David Kambinda](https://github.com/davidsk-tech).
