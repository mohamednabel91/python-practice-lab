# Python Practice Lab

Small command-line Python programs built while practising core Python:
loops, functions, input validation, randomness and clean project structure.

> **بالعربي:** برامج Python صغيرة تعمل من سطر الأوامر، اتعملت للتدريب على أساسيات
> اللغة: الحلقات، والدوال، والتحقق من إدخال المستخدم، والعشوائية، وتنظيم المشروع.

## Projects

| Project | What it does | Concepts practised |
|---|---|---|
| [Hangman](hangman/hangman.py) | Guess a programming word letter by letter before the drawing is complete (7 lives) | sets, loops, string building, ASCII art |
| [Password Generator](password_generator/password_generator.py) | Generates a secure password (8-64 characters) with at least one lowercase, uppercase, digit and symbol | `secrets` module, validation, unit tests |
| [Rock, Paper, Scissors](rock_paper_scissors/rock_paper_scissors.py) | Play against the computer; first to 3 wins | dictionaries, game rules as data, score tracking |

## Project Structure

```text
python-practice-lab/
├── hangman/
│   └── hangman.py
├── password_generator/
│   ├── __init__.py
│   └── password_generator.py
├── rock_paper_scissors/
│   └── rock_paper_scissors.py
├── tests/
│   └── test_password_generator.py
├── .gitignore
├── pyproject.toml
└── README.md
```

## Run a Program

Python 3.12 or newer. No third-party packages are needed to play.

```powershell
python hangman/hangman.py
python password_generator/password_generator.py
python rock_paper_scissors/rock_paper_scissors.py
```

> **ملحوظة:** البرامج بتستخدم emoji؛ لو ظهرت رموز غريبة في الـ terminal استخدم
> PowerShell 7 أو Windows Terminal.

## Tests and Code Quality

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install ruff pytest pytest-cov

ruff check .
ruff format --check .
python -m pytest
```

The password generator is covered by unit tests: exact length, every character
type present, invalid lengths rejected, randomness and input re-prompting.

## Author

**Mohamed Nabel** - [github.com/mohamednabel91](https://github.com/mohamednabel91)
