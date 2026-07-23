# Task Automation with Python Scripts

A beginner-friendly, cross-platform Python application that automates common repetitive tasks, wrapped in an easy-to-use interactive terminal menu.

---

## 📋 Table of Contents
1. [Project Overview](#project-overview)
2. [Features](#features)
3. [Technologies Used](#technologies-used)
4. [Required Libraries](#required-libraries)
5. [Installation Guide](#installation-guide)
6. [Project Structure](#project-structure)
7. [Usage Instructions](#usage-instructions)
8. [Sample Output](#sample-output)
9. [Future Improvements](#future-improvements)

---

## 🔍 Project Overview
This project comprises three practical Python automation scripts controlled via a centralized command-line interface. It demonstrates core Python skills like file system manipulation (`os`, `shutil`), regular expressions (`re`), fetching remote webpages (`requests`), parsing HTML content (`BeautifulSoup`), cross-platform terminal styles (`colorama`), and system event logging.

---

## ⚡ Features
- **Easy-to-use menu-driven interface**: Access all three automation scripts from a single console menu.
- **Image File Organizer**: Automatically scans folders, handles filename collisions, and organizes images (`.png`, `.jpg`, `.jpeg`) into a target directory.
- **Email Extractor**: Uses regular expressions to extract unique, valid email addresses from text files, de-duplicates them, and exports them.
- **Website Title Scraper**: Fetches web markup, parses it to retrieve `<title>` tags, and handles network problems, invalid schemas, and connection timeouts gracefully.
- **Robust Error Handling**: Prevents crashes from missing files, incorrect input types, or connection timeouts.
- **Centralized Event Logging**: Appends a standard timestamped record to `automation_log.txt` for every action.
- **Colored Terminal Output**: Cross-platform support for colorful, readable success, info, and error outputs in the terminal.

---

## 🛠 Technologies Used
- **Python 3.8+**
- **os** & **shutil** (Standard Library)
- **re** (Standard Library)
- **datetime** (Standard Library)
- **requests** (v2.28+)
- **beautifulsoup4** (v4.11+)
- **colorama** (v0.4.5+)

---

## 📦 Required Libraries
All third-party requirements are listed inside `requirements.txt`:
* **requests**: Used to send HTTP requests to servers.
* **beautifulsoup4**: Used for parsing XML and HTML pages.
* **colorama**: Used to enable colored ANSI console text formatting on Windows and Unix-like environments.

---

## 🚀 Installation Guide

### Prerequisites
- Python 3.8 or higher installed. You can check your version by running:
  ```bash
  python --version
  ```

### Steps
1. **Clone or download the project** directory:
   ```bash
   cd "path/to/Tasks Automation with python scripts"
   ```

2. **Set up a Virtual Environment (Optional but Recommended)**:
   ```bash
   # On Windows
   python -m venv venv
   .\venv\Scripts\activate

   # On macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

---

## 📂 Project Structure
```text
Task-Automation-Python/
│
├── main.py                # Main CLI controller loop & menu router
├── image_organizer.py     # Script to scan folders and move images
├── email_extractor.py     # Script to extract and de-duplicate email list
├── website_scraper.py     # Script to request web pages and parse title tags
├── requirements.txt       # Third-party dependency definitions
├── README.md              # Documentation and guide (this file)
│
├── input.txt              # Sample text containing dummy text and raw emails
├── emails.txt             # Dynamically created list of unique emails
├── website_title.txt      # Dynamically created text containing scraped titles
├── automation_log.txt     # Dynamically created log entries of actions
└── Images/                # Default directory where organized images are moved
```

---

## 🎮 Usage Instructions
1. Run the controller script:
   ```bash
   python main.py
   ```
2. Choose one of the options by typing `1`, `2`, `3`, or `4` followed by Enter:
   - **Option 1: Organize Image Files**
     - Prompts you for a source folder (press Enter to scan the current directory).
     - Prompts you for a destination folder (press Enter to save inside `./Images`).
     - Moves images and outputs the count.
   - **Option 2: Extract Email Addresses**
     - Reads `input.txt` by default.
     - Saves de-duplicated unique emails into `emails.txt`.
   - **Option 3: Scrape Website Title**
     - Prompts you for a website URL (e.g. `google.com` or `https://github.com`).
     - Retrieves the title tag and writes it to `website_title.txt`.
   - **Option 4: Exit**
     - Safely closes the CLI menu.

---

## 📝 Sample Output

### Main Menu Interface
```text
=============================
 Python Task Automation
=============================
1. Organize Image Files
2. Extract Email Addresses
3. Scrape Website Title
4. Exit
=============================
Enter your choice (1-4):
```

### Logging Entries in `automation_log.txt`
```text
[2026-07-23 22:48:10] [INFO] [Main Controller] - Task automation tool started.
[2026-07-23 22:48:19] [INFO] [Image Organizer] - Moved file 'logo.png' to 'C:\Users\...\Images\logo.png'
[2026-07-23 22:48:19] [INFO] [Image Organizer] - Image organization completed. Total files moved: 1
[2026-07-23 22:49:05] [INFO] [Email Extractor] - Extracted 5 unique emails (from 8 total matches) and saved to 'emails.txt'.
[2026-07-23 22:50:11] [INFO] [Web Scraper] - Successfully scraped URL 'https://google.com' -> 'Google'
```

---

## 🔮 Future Improvements
- **Scheduler integration**: Allow running automation scripts on a recurring timeline (e.g., cron job or Windows Task Scheduler).
- **GUI Wrapper**: Add a graphical interface using Tkinter or PySide/PyQt.
- **Support for more formats**: Enhance the Image Organizer to support custom configurations (e.g., grouping by file extension subfolders `.png/`, `.jpg/`, or sorting by date).
- **Batch Web Scraping**: Allow scraping a list of URLs from a text file in bulk.
