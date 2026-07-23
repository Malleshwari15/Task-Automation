import os
import requests
from bs4 import BeautifulSoup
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

def scrape_website_title(url, output_path="website_title.txt"):
    """
    Fetches the website URL, extracts the HTML title tag, and saves it to output_path.
    Gracefully handles missing schemas, connection issues, timeouts, and missing title tags.
    """
    url = url.strip()
    if not url:
        print("Error: URL cannot be empty.")
        return False

    # Auto-prepend scheme if missing
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
        print(f"No protocol specified. Defaulting to: {url}")

    print(f"\nFetching URL: {url}")
    print(f"Saving title to: {output_path}")

    # Standard User-Agent to avoid getting blocked by web servers
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }

    try:
        # Request with a 7-second timeout
        response = requests.get(url, headers=headers, timeout=7)
        response.raise_for_status()  # Check for HTTP errors (4xx, 5xx)

        # Parse HTML content
        soup = BeautifulSoup(response.text, "html.parser")
        
        # Locate the <title> tag
        title_tag = soup.find("title")
        
        if title_tag and title_tag.string:
            title_text = title_tag.string.strip()
        else:
            title_text = "No Title Found"
            print("Warning: Webpage fetched successfully, but no <title> tag was found.")

        # Save title to file
        with open(output_path, "w", encoding="utf-8") as file:
            file.write(title_text + "\n")

        success_msg = f"Successfully scraped title: '{title_text}' and saved to '{output_path}'."
        print(success_msg)
        log_event("Web Scraper", f"Successfully scraped URL '{url}' -> '{title_text}'")
        return True

    except requests.exceptions.Timeout:
        msg = f"Request timed out while connecting to '{url}'."
        print(f"Error: {msg}")
        log_event("Web Scraper", msg, "ERROR")
    except requests.exceptions.ConnectionError:
        msg = f"Failed to connect to server at '{url}'. Please check the URL or your internet connection."
        print(f"Error: {msg}")
        log_event("Web Scraper", msg, "ERROR")
    except requests.exceptions.HTTPError as e:
        msg = f"HTTP Error occurred: {e}"
        print(f"Error: {msg}")
        log_event("Web Scraper", msg, "ERROR")
    except Exception as e:
        msg = f"An unexpected error occurred: {e}"
        print(f"Error: {msg}")
        log_event("Web Scraper", msg, "ERROR")

    return False

if __name__ == "__main__":
    print("=== Website Title Scraper ===")
    target_url = input("Enter website URL (e.g. google.com): ").strip()
    dst = input("Enter output file path (press Enter for 'website_title.txt'): ").strip()
    
    dst = dst if dst else "website_title.txt"
    scrape_website_title(target_url, dst)
