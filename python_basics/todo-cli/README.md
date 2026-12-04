# Todo CLI
A simple command-line task manager with JSON storage.

## How to run
```bash
python main.py
```

## Features
    - Add, list, mark as done, and delete tasks
    - Automatic saving to tasks.json
    - Shows the number of remaining tasks
    - Handles invalid input and corrupted data files

## Project structure

- todo-cli/
  - main.py       # menu and user input/output
  - storage.py    # load_tasks and save_tasks
  - tasks.json    # created at runtime (git-ignored)
