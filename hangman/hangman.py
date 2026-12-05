# =============================================================================
# Project     : Hangman Game
# File        : hangman.py
# Description : Interactive CLI word guessing game.
# Author      : Mohamed Nabel
# GitHub      : https://github.com/mohamednabel91
# Copyright   : (c) 2026 Mohamed Nabel
# =============================================================================

"""Interactive CLI word guessing game."""

from random import choice

GUESS_WORDS = [
    "python",
    "github",
    "docker",
    "flask",
    "django",
    "sqlite",
    "fastapi",
    "oracle",
    "javascript",
    "typescript",
    "function",
    "variable",
    "compiler",
    "algorithm",
]

HANGMAN_STAGES = (
    r"""  +---+
  |   |
      |
      |
      |
      |
  =========""",
    r"""  +---+
  |   |
  O   |
      |
      |
      |
  =========""",
    r"""  +---+
  |   |
  O   |
  |   |
      |
      |
  =========""",
    r"""  +---+
  |   |
  O   |
 /|   |
      |
      |
  =========""",
    r"""  +---+
  |   |
  O   |
 /|\  |
      |
      |
  =========""",
    r"""  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
  =========""",
    r"""  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
  =========""",
    r"""  +---+
  |   |
  X   |
 /|\  |
 / \  |
      |
  =========""",
)

MAX_LIVES = 7


def play_round() -> None:
    secret_word = choice(GUESS_WORDS)
    guessed_letters = set()
    lives = MAX_LIVES
    wrong_letters = set()

    while lives > 0:
        print(HANGMAN_STAGES[MAX_LIVES - lives])
        display_word = " ".join(
            letter if letter in guessed_letters else "_" for letter in secret_word
        )
        print(f"\nWord : {display_word}")
        print(f"Lives: {lives}")
        print(f"Wrong letters: {', '.join(wrong_letters) or 'None'}")

        if "_" not in display_word:
            print(f"Congratulations! You guessed the word: {secret_word}")
            return

        guess = input("Guess a letter: ").strip().lower()

        if len(guess) != 1 or not "a" <= guess <= "z":
            print("Please enter a single English letter (A-Z).")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            print("Good guess!")
        else:
            wrong_letters.add(guess)
            lives -= 1
            print(f"Wrong guess! You have {lives} lives left.")

    print(HANGMAN_STAGES[MAX_LIVES])
    print(f"\nGame over! The word was: {secret_word}")


def main() -> None:
    while True:
        play_round()
        user_input = input("\nDo you want to play again? (y/n): ").strip().lower()
        if user_input != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
