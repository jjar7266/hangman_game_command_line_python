# =======================================================================
# https://realpython.com
# Course: Build a Hangman Game for the Command Line in Python
# Instructor: Jon Fincher (12/05/2026)
# Coded by: Jose "Joe" Ruiz (12/26/2026)
# hangman_06_game_over.py
# =======================================================================

# Constant defining the maximum number of wrong guesses allowed before losing
MAX_INCORRECT_GUESSES = 6


def game_over(wrong_guesses: int, target_word: str, guessed_letters: set[str]) -> bool:
    """
    Return True if the player has run out of guesses or guessed the full word.
    """
    # Loss condition: check if wrong guesses reached the limit (6)
    if wrong_guesses == MAX_INCORRECT_GUESSES:
        return True

    # Win condition: convert target_word into a set of unique letters and check
    # whether  every required letter is a subset (<=) of guessed_letters
    if set(target_word) <= guessed_letters:
        return True

    # Neither end condition was met, so the game keeps going
    return False
