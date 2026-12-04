# Python Practice Lab 🎮

Small command-line games and tools I build to practise Python outside my main learning track.
Each one is short, runs in the terminal, and needs nothing beyond Python itself.

---

## 🛠️ Projects

### 1. Hangman

(`hangman/hangman.py`)

A word guessing game with programming-related words:

* Picks a random word from a built-in list
* Shows the hangman drawing step by step, with 7 wrong guesses allowed
* Rejects numbers, symbols and letters you already tried
* Lists the wrong letters so far
* Lets you play another round when the game ends

### 2. Password Generator 🔐

(`password_generator/password_generator.py`)

Generates strong random passwords from the terminal:

* Length between 8 and 64 characters, checked before generating
* Every password has at least one lowercase letter, one uppercase letter, one digit and one symbol
* Uses the `secrets` module instead of `random`, so the output is safe to use as a real password
* Covered by unit tests (`tests/test_password_generator.py`)

### 3. Rock, Paper, Scissors

(`rock_paper_scissors/rock_paper_scissors.py`)

A match against the computer, first to 3 wins:

* Numbered menu with an exit option
* Win rules stored as data instead of a long `if` chain
* Keeps the score round by round and shows the final result
* Handles text or out-of-range input without crashing

---

## 🧠 Concepts Practiced

* Loops and game state (`while`, `break`, `continue`)
* Sets, tuples and dictionaries
* Input validation and defensive checks
* `random` vs `secrets` and when each one fits
* Raising exceptions (`ValueError`) for invalid arguments
* Unit testing with `pytest` (`parametrize`, `monkeypatch`, `capsys`)
* Linting and formatting with Ruff

---

## ▶️ How to Run

Python 3.12 or newer:

```powershell
python hangman/hangman.py
python password_generator/password_generator.py
python rock_paper_scissors/rock_paper_scissors.py
```

Run the tests:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install pytest ruff
python -m pytest
```

---

## 👨‍💻 Author

**Mohamed Nabel**  
*Procurement & Operations Professional | Python Automation*

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat&logo=linkedin)](https://www.linkedin.com/in/mohamed-abdeldayem-b80174a5)
[![GitHub](https://img.shields.io/badge/GitHub-mohamednabel91-181717?style=flat&logo=github)](https://github.com/mohamednabel91)
