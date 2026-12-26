# =======================================================================
# https://realpython.com
# Course: Build a Hangman Game for the Command Line in Python
# Instructor: Jon Fincher (12/05/2026)
# Coded by: Jose "Joe" Ruiz (11/03/2026)
# hangman_03_get_and_validate_input.py
# =======================================================================

# Import the built-in string module so we can check against lowercase ASCII letters
import string


def get_player_input(guessed_letters):
    """
    Prompt the player until they enter a valid, unguessed single letter.
    """
    # Keep asking for input until the player enters a valid letter
    while True:
        # Read the player's guess from the terminal and convert it to lowercase
        player_input = input("Guess a letter: ").lower()
        # Check whether the input passes all validation rules
        if _validate_input(player_input, guessed_letters):
            # Return the clean, valid letter and exit the loop
            return player_input


def _validate_input(player_input, guessed_letters):
    """
    Return True if player_input is our new lowercase letter a-z.
    """
    return (
        # Ensure the player typed exactly one character (blocks empty or multi-letter input)
        len(player_input) == 1
        # Ensure that character is a standard English letter from 'a' to 'z'
        and player_input in string.ascii_lowercase
        # Ensure the player has not already guessed this letter earlier in the game
        and player_input not in guessed_letters
    )




