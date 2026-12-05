# =============================================================================
# Project     : Rock, Paper, Scissors
# File        : test_rock_paper_scissors.py
# Description : Tests for round results, match end and invalid input.
# Author      : Mohamed Nabel
# GitHub      : https://github.com/mohamednabel91
# Copyright   : (c) 2026 Mohamed Nabel
# =============================================================================

"""Tests for round results, match end and invalid input."""

import pytest

from rock_paper_scissors import rock_paper_scissors as rps


def run_match(monkeypatch, capsys, player_choices, computer_choices):
    answers = iter(player_choices)
    picks = iter(computer_choices)
    monkeypatch.setattr("builtins.input", lambda _prompt: next(answers))
    monkeypatch.setattr(rps, "choice", lambda _choices: rps.CHOICES[next(picks)])
    monkeypatch.setattr(rps.time, "sleep", lambda _seconds: None)

    rps.play_match()

    assert next(answers, None) is None
    assert next(picks, None) is None
    return capsys.readouterr().out


@pytest.mark.parametrize(
    ("player", "computer", "result", "score"),
    [
        (1, 1, "It's a tie!", "You: 0  -  Computer: 0"),
        (1, 2, "Computer wins this round!", "You: 0  -  Computer: 1"),
        (1, 3, "You win this round!", "You: 1  -  Computer: 0"),
        (2, 1, "You win this round!", "You: 1  -  Computer: 0"),
        (2, 2, "It's a tie!", "You: 0  -  Computer: 0"),
        (2, 3, "Computer wins this round!", "You: 0  -  Computer: 1"),
        (3, 1, "Computer wins this round!", "You: 0  -  Computer: 1"),
        (3, 2, "You win this round!", "You: 1  -  Computer: 0"),
        (3, 3, "It's a tie!", "You: 0  -  Computer: 0"),
    ],
)
def test_round_result_and_score(monkeypatch, capsys, player, computer, result, score):
    output = run_match(monkeypatch, capsys, [str(player), "4"], [computer])

    assert result in output
    assert f"Score  |  {score}" in output
    assert "Exiting the game" in output


@pytest.mark.parametrize(
    ("computer", "winner", "score"),
    [
        (3, "You", "You: 3  -  Computer: 0"),
        (2, "Computer", "You: 0  -  Computer: 3"),
    ],
)
def test_match_ends_at_three_wins(monkeypatch, capsys, computer, winner, score):
    output = run_match(monkeypatch, capsys, ["1"] * 3, [computer] * 3)

    assert f"Final Score  |  {score}" in output
    assert f"Winner: {winner}!" in output


def test_invalid_inputs_do_not_start_a_round(monkeypatch, capsys):
    output = run_match(monkeypatch, capsys, ["oops", "0", "9", "4"], [])

    assert output.count("Invalid input") == 1
    assert output.count("Invalid choice") == 2
    assert "Computer chose" not in output
    assert "Exiting the game" in output
