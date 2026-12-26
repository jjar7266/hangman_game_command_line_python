[![Sponsor](https://img.shields.io/badge/Sponsor-❤️-red)](https://github.com/sponsors/jjar7266)

<a href="https://buymeacoffee.com/jjar7266" target="_blank">
  <img src="https://cdn.buymeacoffee.com/buttons/default-orange.png" alt="Buy Me A Coffee" height="41" width="174">
</a>

# RealPython.com — by Jon Fincher (Dec 05, 2026)
# coded by Jose 'Joe' Ruiz (Dec 2026)

# Build a Hangman Game for the Command Line in Python

### Learning Path Repository

This repository tracks my completed step-by-step build of a command-line Hangman game in Python, following Jon Fincher's tutorial on [Real Python](https://realpython.com). Each stage is saved as a standalone module so I can inspect, test, and import every part of the game independently before combining them in the final game loop.

---

## Project Structure & Progress

* [x] **Step 1: Project Setup & Word List** (`words.txt`)
  * Created the `words.txt` dictionary file containing the pool of secret words for the game.
* [x] **Step 2: Select a Secret Word** (`hangman_02_select_word.py`)
  * Built `select_word()` using `pathlib` and `random.choice()` to read `words.txt`, pick a random word, and strip trailing whitespace.
* [x] **Step 3: Get and Validate Player Input** (`hangman_03_get_and_validate_input.py`)
  * Built `get_player_input()` and `_validate_input()` to prompt the player in a loop until they enter a single, unguessed lowercase letter (`a`–`z`).
* [x] **Step 4: Display Guessed Letters and Word** (`hangman_04_display_guessed_letters_and_word.py`)
  * Built `join_guessed_letters()` to sort and format guessed letters, and `build_guessed_word()` to reveal matched letters while masking unguessed letters with underscores (`_`).
* [x] **Step 5: Draw the Hanged Man** (`hangman_05_draw_hanged_man.py`)
  * Built `draw_hanged_man()` with a 7-stage ASCII-art gallows list (`0` to `6` wrong guesses).
* [x] **Step 6: Check for Game Over** (`hangman_06_game_over.py`)
  * Defined `MAX_INCORRECT_GUESSES = 6` and built `game_over()` using set subset comparison (`set(target_word) <= guessed_letters`) to detect wins and losses.
* [x] **Step 7: Run the Game Loop** (`hangman_07_game_loop.py`)
  * Imported all modules from Steps 2–6 into the complete playable command-line game loop.

---

## How to Play

Make sure your terminal is inside the project directory, then run the Step 7 script:

```powershell
python hangman_07_game_loop.py
```

---

## How to Test Individual Steps in the REPL

Start the standard Python interactive shell inside the project directory to import and test any module:

```powershell
python
```

```python
from hangman_02_select_word import select_word
from hangman_03_get_and_validate_input import get_player_input
from hangman_04_display_guessed_letters_and_word import (
    build_guessed_word,
    join_guessed_letters,
)
from hangman_05_draw_hanged_man import draw_hanged_man
from hangman_06_game_over import MAX_INCORRECT_GUESSES, game_over
```
