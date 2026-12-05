# =============================================================================
# Project     : To-Do List
# File        : test_todo_list.py
# Description : Tests for task validation and loading.
# Author      : Mohamed Nabel
# GitHub      : https://github.com/mohamednabel91
# Copyright   : (c) 2026 Mohamed Nabel
# =============================================================================

"""Tests for task validation and loading."""

import json
from datetime import datetime

import pytest

from todo_list import todo_list


@pytest.mark.parametrize(
    "record",
    [
        None,
        {},
        {"task": None},
        {"task": 42},
        {"task": "   "},
        {"task": "Buy milk", "done": "false"},
    ],
)
def test_clean_task_rejects_invalid_records(record):
    assert todo_list.clean_task(record) is None


def test_clean_task_preserves_legacy_record():
    result = todo_list.clean_task({"task": " Buy milk "})

    assert result is not None
    assert result["task"] == "Buy milk"
    assert result["done"] is False
    assert result["complete_time"] is None
    assert datetime.fromisoformat(result["create_time"])


def test_load_tasks_skips_invalid_records(tmp_path, monkeypatch, capsys):
    path = tmp_path / "tasks.json"
    monkeypatch.setattr(todo_list, "TASKS_FILE", path)
    monkeypatch.setattr(todo_list, "tasks", [])
    path.write_text(
        json.dumps(
            [
                {"task": None, "done": "false"},
                {"task": "Buy milk", "done": False, "create_time": "2026-12-05"},
                {"task": "Pay bill", "done": True, "complete_time": "2026-12-05"},
            ]
        ),
        encoding="utf-8",
    )

    todo_list.load_tasks()

    assert [(task["task"], task["done"]) for task in todo_list.tasks] == [
        ("Buy milk", False),
        ("Pay bill", True),
    ]
    assert "Skipped 1 invalid task record(s)." in capsys.readouterr().out


def test_load_tasks_backs_up_malformed_json(tmp_path, monkeypatch):
    path = tmp_path / "tasks.json"
    monkeypatch.setattr(todo_list, "TASKS_FILE", path)
    monkeypatch.setattr(todo_list, "tasks", [])
    path.write_text("{invalid", encoding="utf-8")

    todo_list.load_tasks()

    assert todo_list.tasks == []
    assert not path.exists()
    (backup,) = tmp_path.glob("tasks.backup-*.json")
    assert backup.read_text(encoding="utf-8") == "{invalid"
