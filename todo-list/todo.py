#!/usr/bin/env python3
"""Simple command-line todo list.

Usage:
    python3 todo.py add "Buy milk"
    python3 todo.py list
    python3 todo.py done 1
    python3 todo.py delete 2
    python3 todo.py clear

Tasks are stored in todos.json next to this script (created on first use).
Only the Python standard library is used.
"""

import json
import sys
from pathlib import Path

DATA_FILE = Path(__file__).with_name("todos.json")


def load_tasks():
    if not DATA_FILE.exists():
        return []
    try:
        data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return []
    return data if isinstance(data, list) else []


def save_tasks(tasks):
    DATA_FILE.write_text(json.dumps(tasks, indent=2, ensure_ascii=False), encoding="utf-8")


def cmd_add(title):
    tasks = load_tasks()
    tasks.append({"title": title, "done": False})
    save_tasks(tasks)
    print(f"Added #{len(tasks)}: {title}")


def cmd_list():
    tasks = load_tasks()
    if not tasks:
        print("No tasks yet. Add one with: python3 todo.py add \"Your task\"")
        return
    for i, task in enumerate(tasks, start=1):
        mark = "[x]" if task.get("done") else "[ ]"
        print(f"{i}. {mark} {task.get('title', '')}")


def cmd_done(number):
    tasks = load_tasks()
    if not 1 <= number <= len(tasks):
        print(f"No task #{number}. Use `python3 todo.py list` to see the numbers.")
        return
    tasks[number - 1]["done"] = True
    save_tasks(tasks)
    print(f"Done #{number}: {tasks[number - 1]['title']}")


def cmd_delete(number):
    tasks = load_tasks()
    if not 1 <= number <= len(tasks):
        print(f"No task #{number}. Use `python3 todo.py list` to see the numbers.")
        return
    removed = tasks.pop(number - 1)
    save_tasks(tasks)
    print(f"Deleted #{number}: {removed['title']}")


def cmd_clear():
    save_tasks([])
    print("All tasks cleared.")


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 0
    command, args = argv[1], argv[2:]
    if command == "add" and args:
        cmd_add(" ".join(args))
    elif command == "list" and not args:
        cmd_list()
    elif command == "done" and len(args) == 1 and args[0].isdigit():
        cmd_done(int(args[0]))
    elif command == "delete" and len(args) == 1 and args[0].isdigit():
        cmd_delete(int(args[0]))
    elif command == "clear" and not args:
        cmd_clear()
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
