# Python File Organizer

## Project Overview
Python File Organizer is a command-line application that automatically organizes files into separate folders based on their file extensions. It helps keep directories clean and organized.

## Features
- Automatically categorizes files into different folders.
- Supports Images, Documents, Videos, Music, Code, and Others.
- Dry-run mode to preview file movements without moving files.
- Duplicate filename handling to prevent overwriting.
- Skips hidden files and subdirectories.
- Maintains an activity log using `organizer.log`.
- Displays an organization summary after execution.
- Handles invalid source directories.

## Technologies Used
- Python 3
- pathlib
- os
- shutil
- logging
- argparse

## Project Structure

```text
Task_2_File_Organizer/
│
├── Sample_Files/
├── Organized_Files/
│   ├── Documents/
│   ├── Images/
│   ├── Music/
│   └── Videos/
│
├── Screenshots/
├── file_organizer.py
├── organizer.log
└── README.md
```

## How to Run

### 1. Open the project directory

```bash
cd Task_2_File_Organizer
```

### 2. Preview file movements (Dry Run)

```bash
python file_organizer.py Sample_Files Organized_Files --dry-run
```

### 3. Organize files

```bash
python file_organizer.py Sample_Files Organized_Files
```

## Sample Output

```text
========== ORGANIZATION SUMMARY ==========

Total Files: 4
Images: 1
Documents: 1
Videos: 1
Music: