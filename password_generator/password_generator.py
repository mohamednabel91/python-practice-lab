# =============================================================================
# Project     : Password Generator
# File        : password_generator.py
# Description : Generates secure random passwords.
# Author      : Mohamed Nabel
# GitHub      : https://github.com/mohamednabel91
# Copyright   : (c) 2026 Mohamed Nabel
# =============================================================================

"""Generate secure random passwords."""

from secrets import SystemRandom, choice
from string import ascii_lowercase, ascii_uppercase, digits, punctuation

MIN_LENGTH = 8
MAX_LENGTH = 64

CHARACTER_SETS = (
    ascii_lowercase,
    ascii_uppercase,
    digits,
    punctuation,
)


def exit_program() -> None:
    """Exit the application gracefully."""

    print("\nProgram terminated by user.")
    raise SystemExit from None


def get_password_length() -> int:
    """Get a valid password length from the user."""

    while True:
        try:
            user_input = input(
                f"Enter the desired password length ({MIN_LENGTH}-{MAX_LENGTH}): "
            ).strip()

        except (KeyboardInterrupt, EOFError):
            exit_program()

        if not user_input.isdecimal():
            print("Please enter a valid number.")
            continue

        try:
            password_length = int(user_input)
        except ValueError:
            print("Please enter a valid number.")
            continue

        if password_length < MIN_LENGTH:
            print(f"Password length must be at least {MIN_LENGTH} characters.")
            continue

        if password_length > MAX_LENGTH:
            print(f"Password length at most {MAX_LENGTH} characters.")
            continue

        return password_length


def generate_password(length: int) -> str:
    """
    Generate a secure password.

    The password always contains at least:
    - one lowercase letter
    - one uppercase letter
    - one digit
    - one symbol
    """

    if type(length) is not int:
        raise TypeError("Password length must be an integer.")

    if not MIN_LENGTH <= length <= MAX_LENGTH:
        raise ValueError(
            f"Password length must be between {MIN_LENGTH} and {MAX_LENGTH}."
        )

    all_characters = "".join(CHARACTER_SETS)

    password_list = [choice(chars) for chars in CHARACTER_SETS]

    password_list.extend(
        choice(all_characters) for _ in range(length - len(CHARACTER_SETS))
    )

    SystemRandom().shuffle(password_list)

    return "".join(password_list)


def main() -> None:
    """Run the password generator."""

    print("=== Secure Password Generator ===\n")

    while True:
        password = generate_password(get_password_length())

        print(f"\nGenerated Password: {password}\n")

        try:
            user_choice = input("Generate another password? (y/n): ").strip().lower()

        except (KeyboardInterrupt, EOFError):
            exit_program()

        if user_choice != "y":
            print("\nExiting the Password Generator. Stay safe!")
            break


if __name__ == "__main__":
    main()
