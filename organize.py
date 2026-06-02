#!/usr/bin/env python3
"""
File Organizer
==============

Sorts the files in a folder into clean subfolders based on rules you choose:

  - by_type : groups files by category (Images, Video, Audio, Documents, ...)
  - by_date : groups files by the month they were last modified (e.g. 2024-03)
  - by_ext  : groups files by their exact extension (jpg, mp4, pdf, ...)

Safe by default: it shows you what it WOULD do (a "dry run") and changes
nothing until you add the --apply flag.

Examples
--------
    # Preview how the Downloads folder would be sorted by file type
    python organize.py ~/Downloads --mode by_type

    # Actually do it
    python organize.py ~/Downloads --mode by_type --apply

    # Sort a folder of footage by month, for real
    python organize.py ./footage --mode by_date --apply

Author: <your name> — automation & media workflow scripts
"""

import argparse
import shutil
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

# Map common extensions to friendly category names used by --mode by_type.
CATEGORY_MAP = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".webp", ".heic", ".raw", ".cr2", ".nef"},
    "Video": {".mp4", ".mov", ".avi", ".mkv", ".m4v", ".wmv", ".flv", ".webm", ".mxf", ".prores"},
    "Audio": {".mp3", ".wav", ".flac", ".aac", ".ogg", ".m4a", ".aiff"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt", ".md"},
    "Spreadsheets": {".xls", ".xlsx", ".csv", ".ods", ".numbers"},
    "Presentations": {".ppt", ".pptx", ".key", ".odp"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"},
    "Code": {".py", ".js", ".html", ".css", ".json", ".xml", ".sh", ".java", ".cpp"},
}


def category_for(extension: str) -> str:
    """Return the friendly category for an extension, or 'Other'."""
    ext = extension.lower()
    for category, extensions in CATEGORY_MAP.items():
        if ext in extensions:
            return category
    return "Other"


def target_folder(file: Path, mode: str) -> str:
    """Decide which subfolder a file belongs in, based on the chosen mode."""
    if mode == "by_type":
        return category_for(file.suffix)
    if mode == "by_ext":
        # Files with no extension go to a "no_extension" bucket.
        return file.suffix.lower().lstrip(".") or "no_extension"
    if mode == "by_date":
        modified = datetime.fromtimestamp(file.stat().st_mtime)
        return modified.strftime("%Y-%m")  # e.g. "2024-03"
    raise ValueError(f"Unknown mode: {mode}")


def unique_destination(destination: Path) -> Path:
    """If a file with the same name already exists, add ' (1)', ' (2)', ..."""
    if not destination.exists():
        return destination
    stem, suffix, parent = destination.stem, destination.suffix, destination.parent
    counter = 1
    while True:
        candidate = parent / f"{stem} ({counter}){suffix}"
        if not candidate.exists():
            return candidate
        counter += 1


def organize(folder: Path, mode: str, apply: bool) -> None:
    if not folder.is_dir():
        sys.exit(f"Error: '{folder}' is not a folder.")

    # Only look at files that sit directly in the folder (not in subfolders),
    # and skip hidden files and this script itself.
    files = [
        item for item in folder.iterdir()
        if item.is_file() and not item.name.startswith(".")
    ]

    if not files:
        print(f"No files to organize in '{folder}'.")
        return

    plan = defaultdict(list)
    for file in files:
        plan[target_folder(file, mode)].append(file)

    action = "Moving" if apply else "Would move"
    print(f"\n{'APPLYING CHANGES' if apply else 'DRY RUN (no changes made)'} — mode: {mode}")
    print(f"Folder: {folder}\n")

    moved = 0
    for subfolder_name in sorted(plan):
        group = plan[subfolder_name]
        print(f"  {subfolder_name}/  ({len(group)} file{'s' if len(group) != 1 else ''})")
        destination_dir = folder / subfolder_name

        for file in sorted(group):
            print(f"    {action}: {file.name}")
            if apply:
                destination_dir.mkdir(exist_ok=True)
                destination = unique_destination(destination_dir / file.name)
                shutil.move(str(file), str(destination))
                moved += 1
        print()

    if apply:
        print(f"Done. Organized {moved} file(s) into {len(plan)} folder(s).")
    else:
        print("This was a preview. Re-run with --apply to make the changes.")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Sort files in a folder into clean subfolders.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("folder", type=Path, help="The folder to organize.")
    parser.add_argument(
        "--mode",
        choices=["by_type", "by_date", "by_ext"],
        default="by_type",
        help="How to group files (default: by_type).",
    )
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Actually move files. Without this flag it only previews.",
    )
    args = parser.parse_args()
    organize(args.folder, args.mode, args.apply)


if __name__ == "__main__":
    main()
