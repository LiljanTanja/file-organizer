# File Organizer

A small Python tool that sorts a messy folder into clean subfolders in
seconds — by file type, by date, or by extension. No more dragging hundreds
of files around by hand.

Built as a portfolio sample of the kind of automation I write for clients.

## What it does

Point it at a folder and it groups the files for you:

| Mode | Result |
|------|--------|
| `by_type` | Groups into `Images/`, `Video/`, `Audio/`, `Documents/`, `Spreadsheets/`, `Code/`, `Archives/`, `Other/` |
| `by_date` | Groups into folders by month, e.g. `2024-03/`, `2024-04/` |
| `by_ext` | Groups by exact extension, e.g. `jpg/`, `mp4/`, `pdf/` |

## Why it's safe

- **Dry run by default.** It shows exactly what it *would* do and changes
  nothing until you add `--apply`. You always see the plan first.
- **No overwrites.** If a file with the same name already exists, it adds
  ` (1)`, ` (2)`, ... instead of replacing anything.
- **Leaves hidden files and subfolders alone** — it only touches the files
  sitting directly in the folder you choose.

## Requirements

Python 3.8 or newer. No extra libraries to install — it uses only the
standard library.

## Usage

```bash
# 1. Preview how your Downloads folder would be sorted by type
python organize.py ~/Downloads --mode by_type

# 2. Happy with the plan? Run it for real
python organize.py ~/Downloads --mode by_type --apply

# Sort a folder of footage into monthly folders
python organize.py ./footage --mode by_date --apply

# Group everything by exact file extension
python organize.py ./exports --mode by_ext --apply
```

## Customizing

The file categories live in the `CATEGORY_MAP` dictionary near the top of
`organize.py`. Add or change extensions there to fit your own workflow —
for example, adding `.mxf` and `.prores` under `Video` for editing projects.

## A note on what I usually deliver

Real client versions are tailored to your exact workflow — for example:
renaming files to a naming convention, pulling files from multiple folders,
converting media along the way, or running automatically on a schedule.
Get in touch and tell me what slows you down.
