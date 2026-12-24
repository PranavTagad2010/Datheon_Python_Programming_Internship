# Datheon_Python_Programming_Internship
# 🎮 Project 1 : Hangman Word Guessing Game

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

# 📁 Project 2: Automated File Organizer & Cleanup Utility
Python-Based File Management Automation Project
## 📌 About the Project

Automated File Organizer is a Python-based automation tool that organizes files into different folders based on their file extensions.

It helps reduce the time and effort required to manually organize files by automatically categorizing documents, images, videos, archives, and code files.

The program scans the selected directory, identifies file extensions, creates category-wise folders, and moves files into their appropriate locations.

## 🎯 Project Objectives
Automate the process of file organization.
Reduce manual file management.
Categorize files based on their extensions.
Create folders automatically.
Handle duplicate filenames safely.
Manage file operation errors using exception handling.
Improve productivity through Python automation.

## 🛠️ Technologies Used
Python 3 – Main programming language.
OS Module – Used for directory and file operations.
Shutil Module – Used for moving files.
Pathlib Module – Used for handling file paths.
Visual Studio Code – Development environment.
Git & GitHub – Version control and project hosting.

## ✨ Features
Automatic File Detection: Identifies file types using their extensions.
Smart Categorization: Organizes files into appropriate folders.
Automatic Folder Creation: Creates destination folders when required.
Duplicate File Handling: Prevents overwriting existing files by generating unique filenames.
Unknown File Management: Moves unsupported file types into the Others folder.
Exception Handling: Handles permission errors and other file operation errors.
Execution Summary: Displays successfully moved, skipped, and failed files.

## 📂 File Categories
Category	File Extensions
Documents	.pdf, .docx, .doc, .txt, .xlsx, .pptx
Images	.jpg, .jpeg, .png, .gif, .svg
Videos	.mp4, .mkv, .mov
Archives	.zip, .rar, .7z
Code	.py, .java, .cpp, .html, .css, .js
Others	Unsupported extensions

## 📁 Project Structure
text
Automated File Organizer/
│
├── organizer.py
├── README.md
│
└── test_files/
    ├── Documents/
    ├── Images/
    ├── Videos/
    ├── Archives/
    ├── Code/
    └── Others/


## ⚙️ Installation and Setup
Step 1: Install Python

Download and install Python 3:

https://www.python.org/downloads/

Step 2: Navigate to the Project Folder

Open the project folder in VS Code.

Step 3: Run the Program
bash
python organizer.py

Step 4: Enter the Folder Path

Provide the absolute path of the directory you want to organize when prompted.


## 🚀 How It Works
Run the Python program.
Enter the folder path.
The program scans the selected directory.
It identifies file extensions.
It creates category-wise folders.
It moves files into their respective folders.
It displays an execution summary.

## 💻 Sample Output
text
Starting file organization...

Moved: resume.pdf -> Documents
Moved: photo.jpg -> Images
Moved: video.mp4 -> Videos
Moved: project.zip -> Archives
Moved: main.py -> Code

========== EXECUTION SUMMARY ==========

Files moved: 5
Files skipped: 0
Files failed: 0

=======================================


## 🧠 Python Concepts Implemented
Variables and data types.
Dictionaries.
Functions.
Loops and conditional statements.
File and directory handling.
Exception handling using try-except.
Python standard libraries.
File extension identification.
Automation techniques.

## 🔮 Future Improvements
Develop a graphical user interface using Tkinter.
Implement a dry-run mode.
Add logging functionality.
Generate file organization statistics.
Support additional file formats.
Implement scheduled file organization.
Add recursive directory scanning.

## ⚠️ Important Note
Always test the application using a sample directory before organizing important files.
Keep backups of important data.
The current version organizes files directly inside the selected directory and does not recursively organize existing subdirectories.

Project Status: Completed – Basic Version

Language: Python 3

Developed as part of: Python Programming Internship


⭐ If you find this project useful, don't forget to give it a star!
