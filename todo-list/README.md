# Todo List (CLI)

A simple command-line todo list app in Python. Add tasks, list them, mark them done, or delete them. Tasks are saved in `todos.json` next to the script, so they survive between runs.

No dependencies — Python 3.8+ standard library only.

## Run it

```bash
python3 todo.py add "Buy milk"
python3 todo.py add "Finish assignment"
python3 todo.py list
python3 todo.py done 1
python3 todo.py delete 2
python3 todo.py clear
```

Running `python3 todo.py` with no arguments shows the help text.

## Example session

```text
$ python3 todo.py add "Buy milk"
Added #1: Buy milk

$ python3 todo.py add "Finish assignment"
Added #2: Finish assignment

$ python3 todo.py list
1. [ ] Buy milk
2. [ ] Finish assignment

$ python3 todo.py done 1
Done #1: Buy milk

$ python3 todo.py list
1. [x] Buy milk
2. [ ] Finish assignment
```

## Files

| File | What it is |
| --- | --- |
| `todo.py` | The whole app — add / list / done / delete / clear |
| `README.md` | This file |
| `LICENSE` | MIT License |
| `.gitignore` | Ignores `todos.json` (your personal task data), caches and venvs |

Note: `todos.json` is created on first use and is git-ignored on purpose — your tasks stay on your own machine and are not committed to the repo.

## License

MIT — see `LICENSE`.
