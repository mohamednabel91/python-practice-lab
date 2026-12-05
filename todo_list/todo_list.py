# =============================================================================
# Project     : To-Do List
# File        : todo_list.py
# Description : CLI task manager with JSON storage and timestamps.
# Author      : Mohamed Nabel
# GitHub      : https://github.com/mohamednabel91
# Copyright   : (c) 2026 Mohamed Nabel
# =============================================================================

"""CLI task manager with JSON storage and timestamps."""

import json
import os
from datetime import datetime
from pathlib import Path

# Keep the data file next to this script, whatever folder it is run from
TASKS_FILE = Path(__file__).resolve().parent / "tasks.json"

tasks = []


def clear_screen():
    """Clear terminal screen (cross-platform)."""
    os.system("cls" if os.name == "nt" else "clear")


def print_header(title: str, emoji: str = ""):
    """Print a simple header."""
    width = 50
    line = "=" * width
    print(f"\n{line}")
    print(f"{emoji}  {title.center(width - 4)}  {emoji}")
    print(f"{line}\n")


def print_section(title: str, emoji: str = ""):
    """Print a section divider."""
    print(f"\n--- {emoji}  {title}  {emoji} ---\n")


def print_success(msg: str):
    print(f"✅  {msg}")


def print_error(msg: str):
    print(f"❌  {msg}")


def print_info(msg: str):
    print(f"ℹ️   {msg}")


def print_warning(msg: str):
    print(f"⚠️   {msg}")


def format_datetime(dt_str: str) -> str:
    """Convert '2026-12-04 14:30:00' to '04/12/2026 14:30'"""
    if not dt_str:
        return "—"
    try:
        dt = datetime.fromisoformat(dt_str)
    except (TypeError, ValueError):
        return str(dt_str)  # show it as-is instead of crashing
    return dt.strftime("%d/%m/%Y %H:%M")


def clean_task(task) -> dict | None:
    """Return a usable task dict, or None if the record can't be used."""
    if not isinstance(task, dict):
        return None
    task_text = task.get("task")
    done = task.get("done", False)
    if not isinstance(task_text, str) or not task_text.strip():
        return None
    if not isinstance(done, bool):
        return None
    create_time = task.get("create_time")
    if not isinstance(create_time, str) or not create_time:
        create_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    complete_time = task.get("complete_time")
    if not isinstance(complete_time, str):
        complete_time = None
    return {
        "task": task_text.strip(),
        "done": done,
        "create_time": create_time,
        "complete_time": complete_time,
    }


# ─── File Operations ───
def load_tasks():
    global tasks
    try:
        with open(TASKS_FILE, encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, list):
            raise TypeError("expected a list of tasks")
        # Fill in missing fields for old tasks and drop records that can't be used
        tasks = [t for t in (clean_task(item) for item in data) if t is not None]
        skipped = len(data) - len(tasks)
        if skipped:
            print_warning(f"Skipped {skipped} invalid task record(s).")
    except FileNotFoundError:
        print_info("No saved tasks found. Starting fresh! 🌱")
        tasks = []
    except (ValueError, TypeError) as e:
        # Keep the damaged file so the next save doesn't overwrite it
        backup = TASKS_FILE.with_name(
            f"tasks.backup-{datetime.now():%Y%m%d-%H%M%S}.json"
        )
        os.replace(TASKS_FILE, backup)
        print_error(f"tasks.json is corrupted, moved to {backup.name}: {e}")
        tasks = []
    else:
        print_success(f"Loaded {len(tasks)} task(s) from tasks.json")


def save_tasks() -> bool:
    """Save tasks to file. Return True on success."""
    try:
        with open(TASKS_FILE, "w", encoding="utf-8") as f:
            json.dump(tasks, f, indent=2, ensure_ascii=False)
        print_success("Tasks saved to tasks.json 💾")
        return True
    except Exception as e:
        print_error(f"Failed to save tasks: {e}")
        return False


# ─── UI Helpers ───
def format_task(task: dict, index: int) -> str:
    """Format a single task."""
    status_icon = "☑" if task["done"] else "☐"
    status_text = "Done" if task["done"] else "Pending"
    task_text = task["task"]

    # Show created time for pending, completed time for done
    if task["done"]:
        time_info = f"Completed: {format_datetime(task['complete_time'])}"
    else:
        time_info = f"Created: {format_datetime(task['create_time'])}"

    return f"  {index:2d}. {status_icon}  {task_text}  [{status_text} - {time_info}]"


def show_menu():
    print_header("TO-DO LIST MENU", "📝")

    options = [
        ("1", "➕", "Add Task", "Create a new task"),
        ("2", "📋", "View Tasks", "List all tasks with status"),
        ("3", "✅", "Complete Task", "Mark a task as done"),
        ("4", "🗑️", "Delete Task", "Remove a task permanently"),
        ("5", "💾", "Save Tasks", "Save to file manually"),
        ("6", "🚪", "Exit", "Save & quit"),
    ]

    for num, emoji, title, desc in options:
        print(f"  [{num}]  {emoji}  {title}")
        print(f"       {desc}")

    print(f"\n{'─' * 50}")


def show_welcome():
    clear_screen()
    print("""
==================================================
      🌟  WELCOME TO YOUR TO-DO LIST  🌟
==================================================
      Stay organized, get things done!
""")


def show_goodbye(saved: bool):
    message = (
        "Your tasks are saved. See you next time!"
        if saved
        else "Warning: your latest changes were NOT saved!"
    )
    print(f"""
==================================================
      👋  THANKS FOR USING TO-DO LIST!  👋
==================================================
      {message}
""")


# ─── Task Operations ───
def add_task():
    print_section("ADD NEW TASK", "➕")
    try:
        task_text = input("📝 Enter task: ").strip()
        create_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        if not task_text:
            print_warning("Task cannot be empty!")
            return

        tasks.append(
            {
                "task": task_text,
                "done": False,
                "create_time": create_time,
                "complete_time": None,
            }
        )
        print_success(f'Added: "{task_text}"')
        save_tasks()
    except KeyboardInterrupt:
        print_info("\nCancelled.")
    except Exception as e:
        print_error(f"Error: {e}")


def view_tasks():
    print_section("YOUR TASKS", "📋")

    if not tasks:
        print("  📭 No tasks yet. Add one to get started!")
        return

    # Sort: pending first, then done (newest first within each group)
    tasks.sort(key=lambda t: t["create_time"], reverse=True)
    tasks.sort(key=lambda t: t["done"])

    total = len(tasks)
    done = sum(1 for t in tasks if t["done"])
    pending = total - done

    print(f"  Total: {total}   Done: {done}   Pending: {pending}\n")

    for i, task in enumerate(tasks, 1):
        print(format_task(task, i))

    print()  # Extra spacing


def complete_task():
    print_section("COMPLETE TASK", "✅")
    if not tasks:
        print_warning("No tasks to complete!")
        return

    view_tasks()
    try:
        num = int(input("🔢 Enter task number: "))
        if 1 <= num <= len(tasks):
            if tasks[num - 1]["done"]:
                print_info("This task is already complete.")
                return
            tasks[num - 1]["done"] = True
            tasks[num - 1]["complete_time"] = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )
            print_success(f'Marked "{tasks[num - 1]["task"]}" as complete! 🎉')
            save_tasks()
        else:
            print_error("Invalid task number.")
    except ValueError:
        print_error("Please enter a valid number.")
    except KeyboardInterrupt:
        print_info("\nCancelled.")


def delete_task():
    print_section("DELETE TASK", "🗑️")
    if not tasks:
        print_warning("No tasks to delete!")
        return

    view_tasks()
    try:
        num = int(input("🔢 Enter task number to delete: "))
        if 1 <= num <= len(tasks):
            removed = tasks.pop(num - 1)
            print_success(f'Deleted: "{removed["task"]}"')
            save_tasks()
        else:
            print_error("Invalid task number.")
    except ValueError:
        print_error("Please enter a valid number.")
    except KeyboardInterrupt:
        print_info("\nCancelled.")


# ─── Main Loop ───
def main():
    show_welcome()
    load_tasks()

    while True:
        show_menu()
        try:
            choice = input("\n👉 Choose option [1-6]: ").strip()

            if choice == "1":
                add_task()
            elif choice == "2":
                view_tasks()
            elif choice == "3":
                complete_task()
            elif choice == "4":
                delete_task()
            elif choice == "5":
                print_section("SAVE", "💾")
                save_tasks()
            elif choice == "6":
                show_goodbye(save_tasks())
                break
            else:
                print_error("Invalid choice. Please enter 1-6.")

        except KeyboardInterrupt:
            print_info("\n\nUse option 6 to exit properly.")
        except EOFError:
            break


if __name__ == "__main__":
    main()
