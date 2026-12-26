# Python Practice Lab 🎮 | v1.0.0

[![tests](https://github.com/mohamednabel91/python-practice-lab/actions/workflows/tests.yml/badge.svg)](https://github.com/mohamednabel91/python-practice-lab/actions/workflows/tests.yml)

Small command-line games and tools I build to practise Python outside my main learning track.
Each one is short, runs in the terminal, and needs nothing beyond Python itself.

---

## 🛠️ Projects

### 1. Hangman

(`hangman/hangman.py`)

A word guessing game with programming-related words:

* Picks a random word from a built-in list
* Shows the hangman drawing step by step, with 7 wrong guesses allowed
* Accepts English letters (A-Z); invalid or repeated guesses do not cost a life
* Lists the wrong letters so far
* Lets you play another round when the game ends

### 2. Password Generator 🔐

(`password_generator/password_generator.py`)

Generates strong random passwords from the terminal:

* Length between 8 and 64 characters with input validation
* Handles invalid input gracefully without crashing
* Supports KeyboardInterrupt (Ctrl+C) and EOF input termination
* Every password contains at least one lowercase letter, one uppercase letter, one digit and one symbol
* Uses the secrets module for cryptographically secure password generation
* Covered by unit tests (tests/test_password_generator.py)

### 3. Rock, Paper, Scissors

(`rock_paper_scissors/rock_paper_scissors.py`)

A match against the computer, first to 3 wins:

* Numbered menu with an exit option
* Win rules stored as data instead of a long `if` chain
* Keeps the score round by round and shows the final result
* Handles text or out-of-range input without crashing

### 4. To-Do List 📝

(`todo_list/todo_list.py`)

A small task manager that keeps your list between runs:

* Add, view, complete and delete tasks from a numbered menu
* Saves to `tasks.json` next to the script after every change
* Records when each task was created and when it was finished
* Shows pending tasks first, newest at the top
* If `tasks.json` gets corrupted, it is moved to a dated backup instead of being overwritten
* Skips broken records in the file instead of crashing

---

## 🧠 Concepts Practiced

* Loops and game state (`while`, `break`, `continue`)
* Sets, tuples and dictionaries
* Input validation and defensive checks
* `random` vs `secrets` and when each one fits
* Raising exceptions (`ValueError`) for invalid arguments
* Reading and writing JSON files, and recovering from bad data
* Working with dates (`datetime`, ISO strings, display formats)
* Unit testing with `pytest` (`parametrize`, `monkeypatch`, `capsys`)
* Linting and formatting with Ruff

---

## ▶️ How to Run

Python 3.12 or newer:

```powershell
python hangman/hangman.py
python password_generator/password_generator.py
python rock_paper_scissors/rock_paper_scissors.py
python todo_list/todo_list.py
```

Set up the development tools (not needed to run the programs):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
```

Run the checks from the project root:

```powershell
python -m pytest
python -m ruff check .
python -m ruff format --check .
python -m pytest --cov --cov-report=term-missing
```

---

## What's New in v1.0.0

* Hangman: Guess a programming word before you run out of seven lives.
* Password Generator: Use `secrets` to generate passwords from 8 to 64 characters long.
* Rock, Paper, Scissors: Play against the computer until one of you wins three rounds.
* To-Do List: Add, view, complete and delete tasks saved in `tasks.json`.
* Tests: Each program has its own `pytest` file in `tests/`. The game tests cover invalid guesses and round results. The password tests check length and character types. The To-Do List tests cover loading tasks, skipping invalid records and backing up malformed JSON.
* GitHub Actions: On every push to `main` and every pull request, the workflow runs `ruff check`, `ruff format --check` and `pytest` on Windows and Ubuntu with Python 3.12 and the latest Python 3.x.
* License: The project uses the MIT License.

---

## Version History

* 1.0.0 - First numbered release of all four command-line programs.

---

## License

This project is licensed under the [MIT License](LICENSE).

---

## 👨‍💻 Author

**Mohamed Nabel**  
*Procurement & Operations Professional | Python Automation*

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat&logo=linkedin)](https://www.linkedin.com/in/mohamed-nabel-abdeldayem-b80174a5)
[![GitHub](https://img.shields.io/badge/GitHub-mohamednabel91-181717?style=flat&logo=github)](https://github.com/mohamednabel91)
