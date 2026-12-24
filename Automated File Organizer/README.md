📁 Automated File Organizer & Cleanup Utility
📌 Project Overview

The Automated File Organizer is a Python-based automation tool that helps users organize files in a directory automatically based on their file extensions.

When a folder contains different types of files such as documents, images, videos, archives, and code files, managing them manually can be time-consuming.

This project solves that problem by automatically identifying file types and moving them into their respective folders.

The main objective of this project is to simplify file management, reduce manual effort, and improve productivity using Python automation.

🎯 Project Objectives
Automate the process of organizing files.
Identify files based on their extensions.
Create category-wise folders automatically.
Move files into their appropriate folders.
Handle duplicate filenames without overwriting existing files.
Handle errors using exception handling.
Display a summary of the file organization process.
🛠️ Technologies Used
Technology	Purpose
Python 3	Main programming language
OS Module	Directory and file operations
Shutil Module	Moving files
Pathlib Module	Handling file paths
VS Code	Development environment
Git & GitHub	Version control and project hosting
⚙️ Features
Automatic File Detection: Identifies file types using their extensions.
Category-Based Organization: Automatically creates folders for different file categories.
File Movement: Moves files into their respective category folders.
Duplicate File Handling: Prevents existing files from being overwritten by generating unique filenames.
Unknown File Handling: Places unsupported file types into an Others folder.
Error Handling: Handles permission errors and other file operation errors.
Execution Summary: Displays the number of successfully moved, skipped, and failed files.
📂 File Categories

The program organizes files into the following categories:

Folder Name	Supported Extensions
Documents	.pdf, .docx, .doc, .txt, .xlsx, .pptx
Images	.jpg, .jpeg, .png, .gif, .svg
Videos	.mp4, .mkv, .mov
Archives	.zip, .rar, .7z
Code	.py, .java, .cpp, .html, .css, .js
Others	All unsupported extensions
📁 Project Structure
text
Automated-File-Organizer/
│
├── organizer.py
│
├── README.md
│
└── test_files/
    ├── Documents/
    ├── Images/
    ├── Videos/
    ├── Archives/
    ├── Code/
    └── Others/

💻 Installation and Setup
Step 1: Install Python

Download and install Python 3 from:

https://www.python.org/downloads/

Step 2: Clone the Repository
bash
git clone https://github.com/YOUR_USERNAME/automated-file-organizer.git

Step 3: Navigate to the Project Directory
bash
cd automated-file-organizer

Step 4: Open the Project in VS Code
bash
code .

Step 5: Run the Program
bash
python organizer.py

🚀 How to Use
Run the Python program.
Enter the absolute path of the folder you want to organize.
The program scans the files in the selected directory.
It identifies each file based on its extension.
It creates the required category folders automatically.
It moves the files into their respective folders.
Finally, it displays an execution summary.
Example Input
text
Enter folder path to organize:
C:\Users\YourName\Downloads

Example Output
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

🧠 Concepts Learned

This project helped me understand and implement the following Python concepts:

Variables and data types
Dictionaries
Functions
Loops and conditional statements
File handling
Directory management
Exception handling
Python standard libraries
Basic automation techniques
🔮 Future Enhancements

The following features can be added to improve the project:

Add a graphical user interface using Tkinter.
Implement a dry-run mode to preview file movements.
Add logging functionality to maintain an activity log.
Generate file organization statistics.
Add support for more file extensions.
Implement automatic file organization at scheduled intervals.
Add recursive folder scanning.
⚠️ Important Note
Always test the program on a sample directory before using it on important folders.
Keep a backup of important files.
The current version organizes files directly inside the selected directory and does not recursively organize existing subdirectories.
👨‍💻 Author

Your Name

Python Developer | Aspiring Software Developer

GitHub: https://github.com/YOUR_USERNAME

📜 License

This project is created for educational and learning purposes.

You are welcome to modify and improve this project.

⭐ If you find this project useful, consider giving it a star on GitHub!