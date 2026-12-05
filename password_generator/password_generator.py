# =============================================================================
# Project     : Password Generator
# File        : password_generator.py
# Description : Generates secure random passwords.
# Author      : Mohamed Nabel
# GitHub      : https://github.com/mohamednabel91
# Copyright   : (c) 2026 Mohamed Nabel
# =============================================================================

"""Generates secure random passwords."""

from secrets import SystemRandom, choice
from string import ascii_lowercase, ascii_uppercase, digits, punctuation

MIN_LENGTH = 8
MAX_LENGTH = 64
CHARACTER_SETS = (ascii_lowercase, ascii_uppercase, digits, punctuation)


def get_password_length() -> int:
    while True:
        user_input = input(
            f"📏 Enter the desired password length "
            f"(minimum {MIN_LENGTH} and maximum {MAX_LENGTH}): "
        ).strip()
        try:
            password_length = int(user_input) if user_input.isdecimal() else None
        except ValueError:
            password_length = None

        if password_length is None:
            print("⚠️  Please enter a valid number.")
        else:
            if password_length < MIN_LENGTH:
                print(f"❌ Password length must be at least {MIN_LENGTH} characters.")
            elif password_length > MAX_LENGTH:
                print(f"❌ Password length must be at most {MAX_LENGTH} characters.")
            else:
                return password_length


def generate_password(length: int) -> str:
    """Return a random password with exactly `length` characters.

    Every password has at least one lowercase letter, one uppercase letter,
    one digit and one symbol. Raises ValueError if the length is out of range.
    """
    if not MIN_LENGTH <= length <= MAX_LENGTH:
        raise ValueError(
            f"Password length must be between {MIN_LENGTH} and {MAX_LENGTH}, "
            f"got {length}."
        )

    all_characters = "".join(CHARACTER_SETS)

    # 1) One guaranteed character from each set
    password_list = [choice(chars) for chars in CHARACTER_SETS]

    # 2) Fill the remaining length randomly
    password_list += [
        choice(all_characters) for _ in range(length - len(CHARACTER_SETS))
    ]

    # 3) Shuffle so the guaranteed characters are not always first
    SystemRandom().shuffle(password_list)
    return "".join(password_list)


def main() -> None:
    print("🛡️  === Secure Password Generator === 🛡️\n")
    while True:
        password = generate_password(get_password_length())
        print(f"\n🔐 Generated Password: {password}\n")
        user_choice = (
            input("🔄 Do you want to generate another password? (y/n): ")
            .strip()
            .lower()
        )
        if user_choice != "y":
            print("\n👋 Exiting the Password Generator. Stay safe!")
            break


if __name__ == "__main__":
    main()
