
import random
from pathlib import Path

# Load words from external text file
def load_words():
    file_path = Path(__file__).parent / "words.txt"

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            words = [
                line.strip().lower()
                for line in file
                if line.strip().isalpha() and len(line.strip()) >= 4
            ]

        if not words:
            raise ValueError("No valid words found!")

        return words

    except FileNotFoundError:
        print("Word file not found!")
        exit()


# ASCII hangman drawings
hangman = [
    """
     +---+
     |   |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
     |   |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|   |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
    =========
    """
]


# Start game
words = load_words()
word = random.choice(words)

guessed_letters = []
wrong_guesses = 0
max_attempts = 6

print("\n===== WELCOME TO HANGMAN =====")

while wrong_guesses < max_attempts:

    print(hangman[wrong_guesses])

    display = ""

    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("Word:", display)
    print("Guessed letters:", guessed_letters)
    print("Attempts remaining:", max_attempts - wrong_guesses)

    if all(letter in guessed_letters for letter in word):
        print("\nCongratulations! You won!")
        break

    guess = input("\nEnter a letter: ").lower().strip()

    if len(guess) != 1 or not guess.isalpha():
        print("Enter only one valid letter!")
        continue

    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct guess!")
    else:
        wrong_guesses += 1
        print("Wrong guess!")

else:
    print(hangman[wrong_guesses])
    print("\nGAME OVER!")
    print("The correct word was:", word)
