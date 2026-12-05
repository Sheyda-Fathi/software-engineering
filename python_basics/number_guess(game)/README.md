# Number Guess Game

Two small text-based games written in Python.

- **Number Guess**: guess a secret number between 1 and 100.
- **Rock, Paper, Scissors**: play against the computer; the first to win 2 rounds wins.

## How to run

```bash
python guess_game.py
python rps_game.py
```
Requires Python 3.8 or newer. No extra packages are needed.

## How to play

### Number Guess
- The computer picks a random number from 1 to 100.
- Type your guess. The game answers `up please` (your guess is too low) or `down please` (too high).
- When you find the number, the game shows how many attempts you needed.
- Press Enter to play again, or type `q` to quit.

### Rock, Paper, Scissors
- Choose 1 (rock), 2 (paper) or 3 (scissors).
- Ties do not count. The first player to win 2 rounds wins the match.
- Press Enter to play again, or type `q` to quit.

## Features

- Input validation: non-numeric and out-of-range guesses are rejected with a clear message.
- Attempt counter for the number game.
- Score display after every round in the rock-paper-scissors game.
- Small functions, each with a single job (for example `get_number`, `check_number`, `play_game`).

## Project structure

```text
number_guess(game)/
  guess_game.py   # number guessing game
  rps_game.py     # rock, paper, scissors
  README.md
```