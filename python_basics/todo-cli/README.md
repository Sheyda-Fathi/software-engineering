# Todo CLI
A simple command-line task manager with JSON storage.

## How to run
```bash
python main.py
```
Requires Python 3.8 or newer. No extra packages are needed.

## Features
- Add, list, mark as done, and delete tasks
- Automatic saving to `tasks.json`
- Shows the number of remaining tasks
- Handles invalid input and corrupted or missing data files

## Example
```text
1) Add  2) List  3) Done  4) Delete  5) Exit
Choose: 1
Task title: Buy bread
Task added

Choose: 2
[ ] 1. Buy bread
1 tasks remaining
```

## Project structure
```text
todo-cli/
  main.py       # menu and user input/output
  storage.py    # load_tasks and save_tasks
  tasks.json    # created at runtime (git-ignored)
```