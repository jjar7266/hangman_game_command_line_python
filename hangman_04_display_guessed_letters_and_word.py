# =======================================================================
# https://realpython.com
# Course: Build a Hangman Game for the Command Line in Python
# Instructor: Jon Fincher (12/05/2026)
# Coded by: Jose "Joe" Ruiz (11/03/2026)
# hangman_04_display_guessed_letters_and_word.py
# =======================================================================


def join_guessed_letters(guessed_letters: set[str]) -> str:
    """
    Sort guessed letters alphabetically and join them with spaces.
    """
    # Sorted() turns the unordered set into an alphabetical list of letters,
    # and " ".join(...) combines them into a single space-separated string (e.g., "a e t")
    return " ".join(sorted(guessed_letters))


def build_guessed_word(target_word: str, guessed_letters: set[str]) -> str:
    """
    Build the masked target word, showing guessed letters and underscores.
    """
    # Create an empty list to hold each revealed letter or "_" placeholder
    current_letters = []

    # Loop through every character in the secret target_word one by one
    for letter in target_word:
        # Check if the player has already guessed this letter
        if letter in guessed_letters:
            # Reveal the actual letter in its matching position
            current_letters.append(letter)
        else:
            # Hide unguessed letters with an underscore placeholder
            current_letters.append("_")

    # Join all letters and underscores with spaces so each character slot is easy to read
    return " ".join(current_letters)


