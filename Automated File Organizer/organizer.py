
import os
import shutil
from pathlib import Path


# STEP 1: Extension mapping

EXTENSION_MAP = {
    ".pdf": "Documents",
    ".docx": "Documents",
    ".doc": "Documents",
    ".txt": "Documents",
    ".xlsx": "Documents",
    ".pptx": "Documents",

    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    ".svg": "Images",

    ".mp4": "Videos",
    ".mkv": "Videos",
    ".mov": "Videos",

    ".zip": "Archives",
    ".rar": "Archives",
    ".7z": "Archives",

    ".py": "Code",
    ".java": "Code",
    ".cpp": "Code",
    ".html": "Code",
    ".css": "Code",
    ".js": "Code"
}


# STEP 2: Identify file category

def get_category(filename):

    extension = Path(filename).suffix.lower()

    return EXTENSION_MAP.get(extension, "Others")


# STEP 3: Handle duplicate filenames

def get_unique_destination(folder, filename):

    destination = folder / filename

    if not destination.exists():
        return destination

    original = Path(filename)
    counter = 1

    while True:

        new_name = (
            f"{original.stem}_{counter}"
            f"{original.suffix}"
        )

        destination = folder / new_name

        if not destination.exists():
            return destination

        counter += 1


# STEP 4: Main organizing function

def organize_folder(folder_path):

    folder = Path(folder_path).expanduser().resolve()

    if not folder.is_dir():
        print("Invalid directory!")
        return

    moved = 0
    failed = 0
    skipped = 0

    print("\nStarting file organization...\n")

    with os.scandir(folder) as entries:

        for entry in entries:

            if not entry.is_file(follow_symlinks=False):
                skipped += 1
                continue

            source = Path(entry.path)
            category = get_category(entry.name)

            destination_folder = folder / category

            try:

                destination_folder.mkdir(
                    parents=True,
                    exist_ok=True
                )

                destination = get_unique_destination(
                    destination_folder,
                    entry.name
                )

                shutil.move(
                    str(source),
                    str(destination)
                )

                print(
                    f"Moved: {entry.name} -> {category}"
                )

                moved += 1

            except PermissionError:

                print(f"Permission denied: {entry.name}")
                failed += 1

            except FileExistsError:

                print(f"File already exists: {entry.name}")
                failed += 1

            except OSError as error:

                print(f"Error with {entry.name}: {error}")
                failed += 1

    print("\n========== EXECUTION SUMMARY ==========")
    print(f"Files moved: {moved}")
    print(f"Files skipped: {skipped}")
    print(f"Files failed: {failed}")
    print("=======================================")


# STEP 5: Program execution

if __name__ == "__main__":

    folder_path = input(
        "Enter folder path to organize: "
    )

    organize_folder(folder_path)
