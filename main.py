import sys
import os
from datetime import datetime

# Initialize colorama for colored terminal output
try:
    from colorama import init, Fore, Style
    init(autoreset=True)
except ImportError:
    # Fallback to empty strings if colorama is not installed
    class DummyColor:
        def __getattr__(self, name):
            return ""
    Fore = DummyColor()
    Style = DummyColor()

# Import the automation modules
try:
    from image_organizer import organize_images
    from email_extractor import extract_emails
    from website_scraper import scrape_website_title
except ImportError as e:
    print(f"Error importing modules: {e}")
    print("Please make sure image_organizer.py, email_extractor.py, and website_scraper.py are in the same directory.")
    sys.exit(1)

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

def display_menu():
    """
    Displays the interactive CLI menu options.
    """
    print("\n" + Fore.BLUE + "=" * 29)
    print(Fore.CYAN + " Python Task Automation")
    print(Fore.BLUE + "=" * 29)
    print(Fore.YELLOW + "1." + Fore.WHITE + " Organize Image Files")
    print(Fore.YELLOW + "2." + Fore.WHITE + " Extract Email Addresses")
    print(Fore.YELLOW + "3." + Fore.WHITE + " Scrape Website Title")
    print(Fore.YELLOW + "4." + Fore.WHITE + " Exit")
    print(Fore.BLUE + "=" * 29)

def main():
    log_event("Main Controller", "Task automation tool started.")
    
    while True:
        display_menu()
        try:
            choice = input(Fore.CYAN + "Enter your choice (1-4): ").strip()
            
            if choice == "1":
                print(Fore.MAGENTA + "\n[Task 1: Organize Image Files]")
                src = input("Enter source folder path (press Enter for current folder): ").strip()
                dst = input("Enter destination folder path (press Enter for './Images'): ").strip()
                
                src = src if src else None
                dst = dst if dst else None
                
                # Run script
                count = organize_images(src, dst)
                print(Fore.GREEN + f"✔ Done! Moved {count} image file(s).")
                
            elif choice == "2":
                print(Fore.MAGENTA + "\n[Task 2: Extract Email Addresses]")
                src = input("Enter input text file path (press Enter for 'input.txt'): ").strip()
                dst = input("Enter output text file path (press Enter for 'emails.txt'): ").strip()
                
                src = src if src else "input.txt"
                dst = dst if dst else "emails.txt"
                
                # Run script
                count = extract_emails(src, dst)
                print(Fore.GREEN + f"✔ Done! Extracted {count} unique email address(es).")
                
            elif choice == "3":
                print(Fore.MAGENTA + "\n[Task 3: Scrape Website Title]")
                url = input("Enter website URL (e.g. google.com): ").strip()
                dst = input("Enter output file path (press Enter for 'website_title.txt'): ").strip()
                
                dst = dst if dst else "website_title.txt"
                
                # Run script
                success = scrape_website_title(url, dst)
                if success:
                    print(Fore.GREEN + "✔ Done! Webpage title scraped successfully.")
                else:
                    print(Fore.RED + "✘ Failed! Check logs and retry with a valid URL.")
                    
            elif choice == "4":
                print(Fore.YELLOW + "\nExiting Python Task Automation. Goodbye!")
                log_event("Main Controller", "Task automation tool exited.")
                break
                
            else:
                print(Fore.RED + "Invalid choice! Please enter a number between 1 and 4.")
                log_event("Main Controller", f"Invalid menu choice entered: '{choice}'", "WARNING")
                
        except KeyboardInterrupt:
            print(Fore.YELLOW + "\n\nProgram interrupted by user. Exiting...")
            log_event("Main Controller", "Program interrupted via KeyboardInterrupt.")
            break
        except Exception as e:
            print(Fore.RED + f"An unexpected error occurred in main loop: {e}")
            log_event("Main Controller", f"Main loop exception: {e}", "ERROR")

if __name__ == "__main__":
    main()
