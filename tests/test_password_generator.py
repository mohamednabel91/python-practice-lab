# =============================================================================
# Project     : Password Generator
# File        : test_password_generator.py
# Description : Tests for password generation and length input.
# Author      : Mohamed Nabel
# GitHub      : https://github.com/mohamednabel91
# Copyright   : (c) 2026 Mohamed Nabel
# =============================================================================

"""Tests for password generation and length input."""

from string import ascii_lowercase, ascii_uppercase, digits, punctuation

import pytest

from password_generator.password_generator import (
    MAX_LENGTH,
    MIN_LENGTH,
    generate_password,
    get_password_length,
)


@pytest.mark.parametrize("length", [MIN_LENGTH, 16, 32, MAX_LENGTH])
def test_password_has_exact_length(length):
    assert len(generate_password(length)) == length


@pytest.mark.parametrize(
    "charset", [ascii_lowercase, ascii_uppercase, digits, punctuation]
)
def test_password_contains_every_character_type(charset):
    for _ in range(50):
        assert any(char in charset for char in generate_password(MIN_LENGTH))


@pytest.mark.parametrize("length", [-1, 0, 2, MIN_LENGTH - 1, MAX_LENGTH + 1])
def test_invalid_length_raises(length):
    with pytest.raises(ValueError, match="between"):
        generate_password(length)


def test_passwords_are_random():
    passwords = {generate_password(16) for _ in range(20)}
    assert len(passwords) == 20


def test_get_password_length_retries_until_valid(monkeypatch, capsys):
    answers = iter(["abc", "\u00b2", "9" * 5000, "5", "100", "\u0661\u0662"])
    monkeypatch.setattr("builtins.input", lambda _prompt: next(answers))

    assert get_password_length() == 12

    output = capsys.readouterr().out
    assert "valid number" in output
    assert "at least" in output
    assert "at most" in output
