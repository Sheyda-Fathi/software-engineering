# Contacts Book

A command-line contact manager with JSON storage.

## How to run

```bash
python main.py
```
## Features

   -  Add, list, search, edit, and delete contacts
   - Contacts sorted by name
   - Case-insensitive search by name or phone
   - Prevents duplicate phone numbers
   - Confirmation before deleting
   - Handles corrupted or missing data files
   - Use fake names and numbers only. Do not commit real personal data.

## Project structure

- contacts-book/
   main.py       # menu and user interface
   storage.py    # load_contacts and save_contacts
   contacts.json # created at runtime (git-ignored)