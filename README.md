# Python Practice Lab

A few small terminal games and tools I wrote while learning Python.

## What's inside

- **Hangman** (`hangman/`): guess the word one letter at a time. You get 7 wrong guesses.
- **Password Generator** (`password_generator/`): makes a random password between 8 and 64
  characters. Every password has at least one lowercase letter, one uppercase letter,
  one number and one symbol.
- **Rock, Paper, Scissors** (`rock_paper_scissors/`): play against the computer. First to 3 wins.

## How to run

You need Python 3.12 or newer. Nothing else to install.

```powershell
python hangman/hangman.py
python password_generator/password_generator.py
python rock_paper_scissors/rock_paper_scissors.py
```

The games print emoji. If they look broken in your terminal, try Windows Terminal or
PowerShell 7.

## Tests

Only the password generator has tests for now.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install pytest ruff
python -m pytest
ruff check .
```

## Author

Mohamed Nabel - [github.com/mohamednabel91](https://github.com/mohamednabel91)
