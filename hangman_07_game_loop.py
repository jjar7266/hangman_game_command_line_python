# =======================================================================
# https://realpython.com
# Course: Build a Hangman Game for the Command Line in Python
# Instructor: Jon Fincher (12/05/2026)
# Coded by: Jose "Joe" Ruiz (12/26/2026)
# hangman_07_game_loop.py
# =======================================================================

# Import all helper functions and constants build across Steps 2 through 6
from hangman_02_select_word import select_word
from hangman_03_get_and_validate_input import get_player_input
from hangman_04_display_guessed_letters_and_word import (
    build_guessed_word,
    join_guessed_letters,
)
from hangman_05_draw_hanged_man import draw_hanged_man
from hangman_06_game_over import MAX_INCORRECT_GUESSES, game_over


# Only start the game when this file is executed directly
if __name__ == "__main__":

    # --- Initial setup ---
    # Pick a random secret word from words.txt
    target_word = select_word()

    # Create an empty set to track every letter the player guesses
    guessed_letters = set()

    # Create the initial masked word made of underscores (e.g., "_ _ _ _ _ _")
    guessed_word = build_guessed_word(target_word, guessed_letters)

    # Start the wrong-guess counter at zero
    wrong_guesses = 0

    # Greet the player before entering the main loop
    print("Welcome to Hangman!")

    # --- Game loop ---
    # Keep repeating turns until the player either wins or reaches 6 wrong guesses
    while not game_over(wrong_guesses, target_word, guessed_letters):

        # Display the current gallows drawing for the number of wrong guesses
        draw_hanged_man(wrong_guesses)

        # Show the masked word with any correctly guessed letters revealed
        print(f"Your word is: {guessed_word}")

        # Show all letters guessed so far in alphabetical order
        print(
            "Current guessed letters: "
            f"{join_guessed_letters(guessed_letters)}\n"
        )

        # Prompt the player for one valid, unguessed lowercase letter
        player_guess = get_player_input(guessed_letters)

        # Check if the guessed letter appears anywhere in the secret word
        if player_guess in target_word:
            print("Great guess!")
        else:
            print("Sorry, it's not there.")
            # Increment the wrong-guess counter so the gallows advances one stage
            wrong_guesses += 1

        # Record the new guess in the set so it cannot be guessed again
        guessed_letters.add(player_guess)

        # Rebuild the masked word to reveal any newly matched letters
        guessed_word = build_guessed_word(target_word, guessed_letters)

    # --- Game over ---
    # Draw the final gallows stage (since the loop exited before drawing the last guess)
    draw_hanged_man(wrong_guesses)

    # Check whether the loop ended due to hitting the maximum wrong guesses
    if wrong_guesses == MAX_INCORRECT_GUESSES:
        print("Sorry, You Lost!")
    else:
        print("Congrats! You did it!")

    # Reveal the secret word at the end of the match
    print(f"Your word was: {target_word}")
    

