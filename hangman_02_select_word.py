# =======================================================================
# https://realpython.com
# Course: Build a Hangman Game for the Command Line in Python
# Instructor: Jon Fincher (12/05/2026)
# Coded by: Jose "Joe" Ruiz (11/03/2026)
# hangman_02_select_word.py
# =======================================================================

# Import Path to build a reliable file path regardless of where the script runs
from pathlib import Path

# Import choice() to pick one random item from a list of words
from random import choice

# Get the exact directory where this Python script is saved
ROOT_DIR = Path(__file__).resolve().parent

# Point directly to words.txt inside that same project directory
WORDS_PATH = ROOT_DIR / "words.txt"


def select_word() -> str:
    """
    Read words from words.txt and return one random word without whitespace.
    """
    # Open words.txt safely in read mode ("r") with UTF-8 encoding;
    # the 'with' block automatically closes the file when finished
    with open(WORDS_PATH, mode="r", encoding="utf-8") as words:
        # Read every line from the file into a list of strings (each ending with '\n')
        word_list = words.readlines()

    # Pick one random word string from word_list and strip off the trailing newline ('\n')
    return choice(word_list).strip()


# Only run the test print below when this file is executed directly (not when imported)
if __name__ == "__main__":
    # Call select_word() and display the chosen word in the terminal to verify Step 2 works
    print(f"Selected word: {select_word()}")



