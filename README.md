# Datheon_Python_Programming_Internship
# 🎮 Hangman Word Guessing Game

A console-based Hangman game developed using **Python**. The game randomly selects an English word from an external text file, and the player must guess the word one letter at a time before running out of attempts.

## 📌 Project Overview

Hangman is a word-guessing game where the player tries to identify a hidden word by suggesting individual letters.

The game provides six incorrect attempts. For every incorrect guess, a part of the hangman is displayed using ASCII art. The player wins by guessing all the letters correctly before reaching the maximum number of mistakes.

## ✨ Features

- **Random Word Selection:** Selects a random word from an external English word database.
- **External Word File:** Loads words from `words.txt`.
- **Hidden Word Display:** Displays underscores for unguessed letters.
- **ASCII Hangman Graphics:** Shows the hangman drawing after each incorrect guess.
- **Six Attempts:** Provides a maximum of six incorrect guesses.
- **Input Validation:** Accepts only one alphabetic character at a time.
- **Duplicate Prevention:** Prevents the player from guessing the same letter repeatedly.
- **Win and Lose Conditions:** Displays appropriate messages when the game ends.

## 🛠️ Technologies Used

- Python 3
- Random Module
- Pathlib Module
- File Handling
- Exception Handling

## 📂 Project Structure

```text
Hangman-Game/
│
├── hangman.py
├── words.txt
└── README.md
```

## ⚙️ Installation and Setup

**Step 1: Install Python**

Download and install Python 3 from:

https://www.python.org/downloads/

**Step 2: Clone the Repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**Step 3: Open the Project Folder**

```bash
cd Hangman-Game
```

**Step 4: Add the Word File**

Place your English word database inside the project folder and rename it to:

`words.txt`

The program filters words to include alphabetic words containing at least four characters.

**Step 5: Run the Game**

```bash
python hangman.py
```

On Windows, you can also use:

```bash
py hangman.py
```

## 🎯 How to Play

1. Run the Python program.
2. The game randomly selects a word.
3. The selected word is displayed as underscores.
4. Enter one alphabetic letter at a time.
5. Correct guesses reveal the matching letters.
6. Incorrect guesses reduce your remaining attempts.
7. Guess the complete word within six incorrect attempts to win.

## 📷 Game Preview

```text
===== WELCOME TO HANGMAN =====

Word: _ _ _ _ _ _

Guessed letters: []

Attempts remaining: 6

Enter a letter: p

Correct guess!

Word: p _ _ _ _ _

Attempts remaining: 6
```

*The displayed word is an illustrative example.*

## 🧠 Concepts Learned

This project demonstrates practical applications of:

- Functions and modular programming
- Lists and loops
- Conditional statements
- Random word selection
- File handling
- Input validation
- Exception handling
- String manipulation

## 🚀 Future Improvements

- Add difficulty levels (Easy, Medium, Hard).
- Implement a Play Again option.
- Add a scoring system.
- Create a graphical user interface (GUI).
- Track the player's winning and losing statistics.

## 👨‍💻 Author

**Developed as a Python Programming Internship Project.**

Language: Python

Project: Hangman Word Guessing Game

---

⭐ If you like this project, consider giving the repository a star!
