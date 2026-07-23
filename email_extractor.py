import os
import re
from datetime import datetime

def log_event(module, message, level="INFO"):
    """
    Appends a formatted log message to automation_log.txt.
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_line = f"[{timestamp}] [{level}] [{module}] - {message}\n"
    try:
        with open("automation_log.txt", "a", encoding="utf-8") as f:
            f.write(log_line)
    except Exception as e:
        print(f"Failed to write to log file: {e}")

def extract_emails(input_path="input.txt", output_path="emails.txt"):
    """
    Reads input_path, extracts valid unique emails using regex, and saves them to output_path.
    """
    input_path = os.path.abspath(input_path)
    output_path = os.path.abspath(output_path)

    print(f"\nReading input file: {input_path}")
    print(f"Saving results to: {output_path}")

    # Validate input file existence
    if not os.path.exists(input_path):
        msg = f"Input file '{input_path}' not found."
        print(f"Error: {msg}")
        log_event("Email Extractor", msg, "ERROR")
        return 0

    # Email regex pattern
    # Matches standard email structures with word boundaries
    email_pattern = re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b')

    try:
        with open(input_path, "r", encoding="utf-8", errors="ignore") as file:
            content = file.read()

        # Find all matches
        raw_emails = email_pattern.findall(content)
        total_found = len(raw_emails)

        # De-duplicate while preserving case-insensitive uniqueness and order of appearance
        seen = set()
        unique_emails = []
        for email in raw_emails:
            email_lower = email.strip().lower()
            if email_lower not in seen:
                seen.add(email_lower)
                unique_emails.append(email_lower)

        unique_count = len(unique_emails)

        # Write unique emails to output file
        with open(output_path, "w", encoding="utf-8") as out_file:
            for email in unique_emails:
                out_file.write(email + "\n")

        summary_msg = f"Extracted {unique_count} unique emails (from {total_found} total matches) and saved to '{output_path}'."
        print(summary_msg)
        log_event("Email Extractor", summary_msg)
        return unique_count

    except Exception as e:
        msg = f"An error occurred during email extraction: {e}"
        print(f"Error: {msg}")
        log_event("Email Extractor", msg, "ERROR")
        return 0

if __name__ == "__main__":
    print("=== Email Address Extractor ===")
    src = input("Enter input text file path (press Enter for 'input.txt'): ").strip()
    dst = input("Enter output text file path (press Enter for 'emails.txt'): ").strip()

    src = src if src else "input.txt"
    dst = dst if dst else "emails.txt"

    extract_emails(src, dst)
