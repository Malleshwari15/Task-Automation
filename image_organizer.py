import os
import shutil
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

def organize_images(source_dir=None, dest_dir=None):
    """
    Scans source_dir for image files (.jpg, .jpeg, .png) and moves them to dest_dir.
    Resolves filename collisions and creates dest_dir if it doesn't exist.
    """
    if source_dir is None:
        source_dir = os.getcwd()
    if dest_dir is None:
        dest_dir = os.path.join(source_dir, "Images")

    # Normalize paths
    source_dir = os.path.abspath(source_dir)
    dest_dir = os.path.abspath(dest_dir)

    print(f"\nScanning folder: {source_dir}")
    print(f"Destination folder: {dest_dir}")

    # Validate source folder
    if not os.path.exists(source_dir):
        msg = f"Source directory '{source_dir}' does not exist."
        print(f"Error: {msg}")
        log_event("Image Organizer", msg, "ERROR")
        return 0

    # Ensure destination folder exists
    if not os.path.exists(dest_dir):
        try:
            os.makedirs(dest_dir)
            log_event("Image Organizer", f"Created destination folder '{dest_dir}'")
        except Exception as e:
            msg = f"Could not create destination directory '{dest_dir}': {e}"
            print(f"Error: {msg}")
            log_event("Image Organizer", msg, "ERROR")
            return 0

    valid_extensions = (".jpg", ".jpeg", ".png")
    files_moved = 0

    try:
        # List all items in source directory
        for item in os.listdir(source_dir):
            src_path = os.path.join(source_dir, item)

            # Skip directories, only process files matching extensions
            if os.path.isfile(src_path) and item.lower().endswith(valid_extensions):
                # Target path in destination folder
                dest_path = os.path.join(dest_dir, item)

                # Resolve filename collisions
                if os.path.exists(dest_path):
                    base, ext = os.path.splitext(item)
                    counter = 1
                    new_filename = f"{base}_{counter}{ext}"
                    dest_path = os.path.join(dest_dir, new_filename)
                    while os.path.exists(dest_path):
                        counter += 1
                        new_filename = f"{base}_{counter}{ext}"
                        dest_path = os.path.join(dest_dir, new_filename)
                    final_filename = new_filename
                else:
                    final_filename = item

                # Move the file
                try:
                    shutil.move(src_path, dest_path)
                    files_moved += 1
                    log_event("Image Organizer", f"Moved file '{item}' to '{os.path.join(dest_dir, final_filename)}'")
                except Exception as e:
                    msg = f"Failed to move file '{item}': {e}"
                    print(f"Error: {msg}")
                    log_event("Image Organizer", msg, "ERROR")

    except Exception as e:
        msg = f"An error occurred while listing directory content: {e}"
        print(f"Error: {msg}")
        log_event("Image Organizer", msg, "ERROR")
        return 0

    # Output summary
    summary_msg = f"Image organization completed. Total files moved: {files_moved}"
    print(summary_msg)
    log_event("Image Organizer", summary_msg)
    return files_moved

if __name__ == "__main__":
    # If run directly, offer interactive path prompts
    print("=== Image File Organizer ===")
    src = input("Enter source folder path (press Enter for current folder): ").strip()
    dst = input("Enter destination folder name/path (press Enter for './Images'): ").strip()
    
    src = src if src else None
    dst = dst if dst else None
    
    organize_images(src, dst)
