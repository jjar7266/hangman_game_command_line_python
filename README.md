[![Sponsor](https://img.shields.io/badge/Sponsor-❤️-red)](https://github.com/sponsors/jjar7266)

<a href="https://buymeacoffee.com/jjar7266" target="_blank">
  <img src="https://cdn.buymeacoffee.com/buttons/default-orange.png" alt="Buy Me A Coffee" height="41" width="174">
</a>

# RealPython.com — by Jon Fincher (Dec 05, 2026)
# coded by Jose 'Joe' Ruiz (Dec 2026)

# Build a Hangman Game for the Command Line in Python

### Learning Path Repository

This repository tracks my step-by-step progress building a command-line Hangman game in Python, following Jon Fincher's tutorial on [Real Python](https://realpython.com). Instead of overwriting a single script, each stage is saved as a standalone file so I can test and reference every part of the build.

---

## Project Structure & Progress

* [x] **Step 1: Project Setup & Word List** (`words.txt`)
  * Created the `words.txt` dictionary file containing the pool of secret words for the game.
* [x] **Step 2: Select a Secret Word** (`hangman_02_select_word.py`)
  * Built `select_word()` to read lines from `words.txt`, pick a random word using `random.choice()`, and strip trailing whitespace.
* [x] **Step 3: Get and Validate Player Input** (`hangman_03_get_and_validate_input.py`)
  * Built `get_player_input()` and `_validate_input()` to prompt the player in a loop until they enter a single, unguessed lowercase letter (`a`–`z`).
* [x] **Step 4: Display Guessed Letters and Word** (`hangman_04_display_guessed_letters_and_word.py`)
  * Built `join_guessed_letters()` to sort and format guessed letters, and `build_guessed_word()` to reveal matched letters while masking unguessed letters with underscores (`_`).
* [ ] **Step 5: Draw the Hanged Man** *(Next)*
* [ ] **Step 6: Check for Game Over**
* [ ] **Step 7: Put It All Together (Game Loop)**

---

## How to Run or Test Individual Steps

Make sure your terminal is inside the project directory, then start the Python interactive shell to import and test any step module:

```bash
python
```

```python
from hangman_02_select_word import select_word
from hangman_03_get_and_validate_input import get_player_input
from hangman_04_display_guessed_letters_and_word import (
    build_guessed_word,
    join_guessed_letters,
)
```
