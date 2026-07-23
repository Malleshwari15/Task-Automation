# Product Requirement Document (PRD)

## Project: Python Task Automation Scripts

---

## 1. Document Control
- **Version**: 1.0
- **Status**: Draft
- **Date**: July 23, 2026
- **Author**: Antigravity AI

---

## 2. Project Overview

### 2.1 Introduction
The **Python Task Automation** project is a suite of three command-line automation scripts wrapped in an interactive menu. The goal of this application is to automate repetitive daily tasks (organizing image files, extracting email addresses, and scraping website titles) using Python. It serves as a beginner-friendly project, showcase portfolio item, and practical tool for office automation.

### 2.2 Project Objectives
- **Automate Repetitive Tasks**: Provide simple, reliable, and single-click automation for three distinct file and web operations.
- **Beginner-Friendly Codebase**: Design code that is clean, modular, extensively commented, and easy to read.
- **Error Resilience**: Implement robust exception handling to prevent crashes from bad user inputs, network timeouts, or missing files.
- **Enhanced UX**: Implement a clean terminal interface with colorized status messages, progress feedback, and log files.

---

## 3. System Architecture & Component Specifications

### 3.1 Script 1: Image File Organizer (`image_organizer.py`)
This component scans a source directory for image files and organizes them into a consolidated target folder.

#### Functional Requirements
- **Scan Source Directory**: Scan the user-designated directory (defaulting to the current working directory) for image extensions: `.jpg`, `.jpeg`, and `.png` (case-insensitive).
- **Consolidate Files**: Move all detected images to a destination folder named `Images/`.
- **Directory Creation**: Automatically detect if `Images/` exists; if not, create it.
- **Handling Filename Collisions**: If a file with the same name already exists in the destination folder, append a unique suffix (e.g., `_1`, `_2`) to prevent overwriting.
- **Execution Summary**: Display the source folder scanned, destination folder, and a count of successfully moved files.

#### User Settings & Customizability (Bonus Feature)
- Allow the user to input a custom source directory path.
- Allow the user to input a custom destination directory name.

---

### 3.2 Script 2: Email Extractor (`email_extractor.py`)
This component parses unstructured text files, identifies valid email addresses, and saves them to a clean text repository.

#### Functional Requirements
- **Read Input File**: Read from a text file named `input.txt` by default.
- **Regular Expression Extraction**: Parse the file content using a regex pattern (e.g., matching standard RFC 5322 specifications or a simplified robust equivalent: `[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}`).
- **De-duplication**: Filter out duplicate email addresses while maintaining either order of appearance or alphabetical ordering.
- **Write Output File**: Save the extracted unique emails to a new file named `emails.txt` (each email on a new line).
- **Execution Summary**: Display the count of total emails scanned and the unique emails extracted.

#### User Settings & Customizability (Bonus Feature)
- Allow the user to choose a custom path for the source text file.
- Allow the user to specify a custom output filename.

---

### 3.3 Script 3: Website Title Scraper (`website_scraper.py`)
This component queries a website URL, fetches the markup, and extracts the HTML title tag.

#### Functional Requirements
- **URL Prompt**: Ask the user to input a target website URL (e.g., `https://google.com`).
- **HTTP Request**: Retrieve the webpage using the `requests` library.
- **HTML Parsing**: Use `BeautifulSoup` (`bs4`) to parse the HTML and locate the `<title>` tag.
- **Save Output**: Extract the text content of the title tag, strip any leading/trailing whitespace, and save it to `website_title.txt`.
- **Robust Exception Handling**:
  - Handle invalid URLs (e.g., missing scheme like `http://` or `https://` by automatically prepending it or showing a helper prompt).
  - Handle connection timeouts (set a timeout limit of 5-10 seconds).
  - Handle HTTP error codes (e.g., 404, 403, 500) gracefully.
  - Handle cases where the webpage does not contain a `<title>` tag.
- **Execution Summary**: Display the retrieved title in the console alongside a success confirmation.

---

### 3.4 Terminal User Interface (TUI) & Main Controller (`main.py`)
A command-line interface that ties all components together.

#### UI Wireframe / Flow
```text
=============================
 Python Task Automation
=============================

1. Organize Image Files
2. Extract Email Addresses
3. Scrape Website Title
4. Exit

Enter your choice:
```

#### Interactive UX Requirements
- **Colored Output**: Use ANSI codes or the `colorama` library to render:
  - Success messages in **Green**
  - Error messages in **Red**
  - Informational headers/prompts in **Cyan** or **Yellow**
- **Continuous Execution**: Keep the menu running in a loop until option `4` (Exit) is selected.
- **Robust Input Validation**: Ensure typing letters, spaces, or out-of-range integers on the menu prompts does not crash the program.

---

### 3.5 Automation Logging (`automation_log.txt`)
All operations must log key details to `automation_log.txt` to help with tracking and troubleshooting.

#### Format
Each log entry must append a single line matching:
`[YYYY-MM-DD HH:MM:SS] [LEVEL] [MODULE] - Message`

#### Example Logs
- `[2026-07-23 22:48:10] [INFO] [Image Organizer] - Moved 5 files from '.' to './Images'`
- `[2026-07-23 22:49:05] [INFO] [Email Extractor] - Extracted 12 unique emails from 'input.txt' to 'emails.txt'`
- `[2026-07-23 22:50:11] [ERROR] [Web Scraper] - Failed to connect to 'http://invalidurl.xyz': Connection aborted`

---

## 4. Technical Requirements

### 4.1 Technology Stack
- **Python**: 3.8+ (Cross-compatible on Windows, macOS, and Linux)
- **Built-in Libraries**:
  - `os`, `shutil` (File and directory manipulation)
  - `re` (Regex pattern matching)
  - `datetime` (Timestamps for logs)
- **Third-Party Libraries** (to be specified in `requirements.txt`):
  - `requests` (Web requests)
  - `beautifulsoup4` (HTML parsing)
  - `colorama` (Cross-platform terminal coloring support)

---

## 5. Directory Structure
The workspace will be organized as follows:

```text
Task-Automation-Python/
│
├── main.py                # Interactive CLI menu and routing logic
├── image_organizer.py     # Logic for scanning and organizing images
├── email_extractor.py     # Logic for reading files and extracting emails
├── website_scraper.py     # Logic for requesting URLs and extracting page titles
├── requirements.txt       # Project dependencies (requests, bs4, colorama)
├── README.md              # Clear project setup, usage instructions, and details
│
├── input.txt              # Sample input containing text and email addresses
├── emails.txt             # Created dynamically containing extracted emails
├── website_title.txt      # Created dynamically containing scraped titles
├── automation_log.txt     # Created dynamically containing execution logs
└── Images/                # Destination directory for moved images
```

---

## 6. Verification and Acceptance Criteria

| ID | Description | Acceptance Criteria |
|:---|:---|:---|
| AC-1 | Image Organization | Scanning a folder containing `.png`, `.jpg`, and `.jpeg` moves them to `Images/`. Folders are created if not present. A summary reports the exact count. |
| AC-2 | Email Extraction | Parsing `input.txt` extracts valid emails, removes duplicates, and saves them to `emails.txt`. Displays total unique emails found. |
| AC-3 | Web Scraping | Fetching a valid URL extracts the `<title>` text, saves it to `website_title.txt`. Handle network errors gracefully. |
| AC-4 | Menu-Driven UI | A terminal-based loop keeps the menu running until option 4 is chosen. Inputs are validated. |
| AC-5 | Centralized Log | Every action writes a timestamped record to `automation_log.txt`. |
| AC-6 | Colored Terminal | Colored outputs (red/green/yellow) display correctly on Windows, macOS, and Linux. |
