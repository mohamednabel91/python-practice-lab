# =============================================================================
# Project     : Hangman Game
# File        : test_hangman.py
# Description : Tests for guess handling and lives in Hangman.
# Author      : Mohamed Nabel
# GitHub      : https://github.com/mohamednabel91
# Copyright   : (c) 2026 Mohamed Nabel
# =============================================================================

"""Tests for guess handling and lives in Hangman."""

import pytest

from hangman import hangman


def run_round(monkeypatch, capsys, guesses):
    answers = iter(guesses)
    monkeypatch.setattr(hangman, "choice", lambda _words: "python")
    monkeypatch.setattr("builtins.input", lambda _prompt: next(answers))

    hangman.play_round()

    assert next(answers, None) is None
    return capsys.readouterr().out


@pytest.mark.parametrize("invalid", ["1", "!", "py", "\u0628"])
def test_invalid_guess_does_not_cost_a_life(monkeypatch, capsys, invalid):
    output = run_round(monkeypatch, capsys, [invalid, " P ", *"ython"])

    assert "Please enter a single English letter" in output
    assert "Wrong guess!" not in output
    assert "Congratulations! You guessed the word: python" in output


def test_repeated_wrong_guess_does_not_cost_another_life(monkeypatch, capsys):
    output = run_round(monkeypatch, capsys, ["x", "x", *"python"])

    assert output.count("Wrong guess!") == 1
    assert "You already guessed that letter." in output
    assert "Congratulations! You guessed the word: python" in output


def test_round_ends_after_seven_wrong_guesses(monkeypatch, capsys):
    output = run_round(monkeypatch, capsys, "abcdefg")

    assert output.count("Wrong guess!") == 7
    assert "0 lives left" in output
    assert "Game over! The word was: python" in output
