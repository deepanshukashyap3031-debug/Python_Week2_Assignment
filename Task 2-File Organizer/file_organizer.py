
# File extensions mapped to their respective categories
from pathlib import Path
import os
import shutil
import logging
import argparse
logging.basicConfig(
    filename="organizer.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
CATEGORY_MAP = {
    # Image files
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    ".bmp": "Images",
    ".webp": "Images",

    # Document files
    ".pdf": "Documents",
    ".doc": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",
    ".xlsx": "Documents",
    ".csv": "Documents",
    ".pptx": "Documents",

    # Video files
    ".mp4": "Videos",
    ".mkv": "Videos",
    ".avi": "Videos",
    ".mov": "Videos",

    # Music files
    ".mp3": "Music",
    ".wav": "Music",
    ".aac": "Music",
    ".flac": "Music",

    # Code files
    ".py": "Code",
    ".java": "Code",
    ".cpp": "Code",
    ".html": "Code",
    ".css": "Code",
    ".js": "Code"
}

def scan_files(source_dir):

    source_path = Path(source_dir)

    if not source_path.exists():
        print("Source directory does not exist!")
        return []

    if not source_path.is_dir():
        print("Please provide a valid directory!")
        return []

    files = []

    for item in source_path.iterdir():

        if item.is_file() and not item.name.startswith("."):
            files.append(item)

    return files

def get_category(file_path):

    extension = file_path.suffix.lower()

    category = CATEGORY_MAP.get(extension, "Others")

    return category

def create_target_folder(file_path, destination_dir):

    category = get_category(file_path)

    target_folder = os.path.join(
        destination_dir, category
    )

    os.makedirs(target_folder, exist_ok=True)

    return target_folder


def get_unique_path(target_folder, file_name):

    target_path = Path(target_folder) / file_name

    counter = 1

    while target_path.exists():

        stem = Path(file_name).stem
        extension = Path(file_name).suffix

        new_name = f"{stem}_{counter}{extension}"

        target_path = Path(target_folder) / new_name

        counter += 1

    return target_path

def move_file(file_path, destination_dir, dry_run=False):

    target_folder = create_target_folder(
        file_path, destination_dir
    )

    unique_path = get_unique_path(
        target_folder, file_path.name
    )

    if dry_run:
        print(f"[DRY RUN] Would move: {file_path.name}")
        return unique_path

    shutil.move(str(file_path), str(unique_path))

    logging.info(f"Moved: {file_path.name} -> {unique_path}")

    print(f"Moved: {file_path.name} -> {target_folder}")

    return unique_path



def parse_arguments():

    parser = argparse.ArgumentParser(
        description="Python File Organizer"
    )

    parser.add_argument(
        "source",
        help="Source directory containing files"
    )

    parser.add_argument(
        "destination",
        help="Destination directory for organized files"
    )

    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview file movements without moving files"
    )

    return parser.parse_args()
    
        

def organize_files(source_dir, destination_dir, dry_run=False):

    files = scan_files(source_dir)

    category_count = {
        "Images": 0,
        "Documents": 0,
        "Videos": 0,
        "Music": 0,
        "Code": 0,
        "Others": 0
    }

    for file_path in files:

        category = get_category(file_path)

        move_file(file_path, destination_dir, dry_run)

        category_count[category] += 1

    print("\n========== ORGANIZATION SUMMARY ==========")

    print(f"Total Files: {len(files)}")

    for category, count in category_count.items():
        print(f"{category}: {count}")

    if dry_run:
        print("\nDry-run completed. No files were moved.")
    else:
        print("\nFile organization completed successfully!")

            
def main():

    args = parse_arguments()

    organize_files(
        args.source,
        args.destination,
        args.dry_run
    )


if __name__ == "__main__":
    main()
