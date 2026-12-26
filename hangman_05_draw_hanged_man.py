# =======================================================================
# https://realpython.com
# Course: Build a Hangman Game for the Command Line in Python
# Instructor: Jon Fincher (12/05/2026)
# Coded by: Jose "Joe" Ruiz (12/26/2026)
# hangman_05_draw_hanged_man.py
# =======================================================================

def draw_hanged_man(wrong_guesses: int) -> None:
    """Print the ASCII-art hanged man stage matching wrong_guesses (0 to 6)."""
    # List of 7 multi-line ASCII stages indexed from 0 (empty gallows) to 6 (full figure)
    hanged_man = [
        # Stage 0: 0 wrong guesses (empty gallows)
        r"""
  -----
  |   |
      |
      |
      |
      |
      |
      |
      |
      |
-------
""",
        # Stage 1: 1 wrong guess (head added)
        r"""
  -----
  |   |
  O   |
      |
      |
      |
      |
      |
      |
      |
-------
""",
        # Stage 2: 2 wrong guesses (torso added)
        r"""
  -----
  |   |
  O   |
 ---  |
  |   |
  |   |
      |
      |
      |
      |
-------
""",
        # Stage 3: 3 wrong guesses (left arm added)
        r"""
  -----
  |   |
  O   |
 ---  |
/ |   |
  |   |
      |
      |
      |
      |
-------
""",
        # Stage 4: 4 wrong guesses (right arm added)
        r"""
  -----
  |   |
  O   |
 ---  |
/ | \ |
  |   |
      |
      |
      |
      |
-------
""",
        # Stage 5: 5 wrong guesses (left leg added)
        r"""
  -----
  |   |
  O   |
 ---  |
/ | \ |
  |   |
 ---  |
/     |
|     |
      |
-------
""",
        # Stage 6: 6 wrong guesses (right leg added — game over)
        r"""
  -----
  |   |
  O   |
 ---  |
/ | \ |
  |   |
 ---  |
/   \ |
|   | |
      |
-------
""",
    ]

    # Look up the ASCII drawing at index `wrong_guesses` and display it in the terminal
    print(hanged_man[wrong_guesses])
