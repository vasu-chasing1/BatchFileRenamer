# Batch File Renamer

**Rename multiple files with custom prefix easily and safely.**

## Features

✨ **Batch Renaming**
- Rename multiple files at once
- Add custom prefix to all files
- Keep file extensions intact
- Recursive directory scanning

🛡️ **Safe Operations**
- Dry-run mode to preview changes
- See exactly what will be renamed
- No accidental overwrites

⚡ **Simple & Fast**
- Clean CLI interface
- Modular, reusable code
- Professional-grade

## How It Works

1. Scan directory for all files
2. Generate new names with your prefix
3. Preview changes (dry-run)
4. Actually rename (or skip)

## Installation

No external dependencies. Uses Python standard library only.

## Usage
```bash
python3 run.py
```

Then follow prompts:
- Enter directory path
- Enter prefix (like "Photo_", "Document_")
- Choose dry-run mode (y/n)

## Example
```
Enter directory: /home/user/photos
Enter prefix: Vacation
Dry run? (y/n): y

Would rename: /home/user/photos/IMG_001.jpg -> Vacation_1.jpg
Would rename: /home/user/photos/IMG_002.jpg -> Vacation_2.jpg
Would rename: /home/user/photos/IMG_003.jpg -> Vacation_3.jpg
✅ Batch Renaming Complete!
```

## Project Structure
```
batch_renamer/
├── batch_renamer_pkg/
│   ├── __init__.py
│   ├── file_scanner.py      (Scan files recursively)
│   ├── name_generator.py    (Generate new names with prefix)
│   ├── renamer.py           (Actually rename files)
│   └── main.py              (CLI interface)
├── run.py                   (Entry point)
└── README.md
```

## How Each Module Works

**file_scanner.py**
- Uses `os.walk()` to scan directory recursively
- Returns list of all file paths

**name_generator.py**
- Takes file list + prefix
- Creates new names with counter
- Returns list of new filenames

**renamer.py**
- Takes old paths + new names
- Dry-run mode: shows preview
- Actual mode: renames files safely
- Error handling for failed renames

**main.py**
- CLI interface
- Gets user inputs
- Orchestrates all modules

## Safety Features

✅ Dry-run mode (preview before acting)
✅ Error handling (won't crash on permission errors)
✅ Keeps file extensions
✅ No file overwrites

## Real-World Uses

- Photographers: Rename photos with date + location
- Documents: Batch rename invoices, reports
- Media: Rename video/audio files consistently
- Archive: Organize files by pattern

## Author

Built as portfolio project learning:
- Modular code design
- File I/O operations
- String manipulation
- CLI applications

## License

This project is licensed under the MIT License - feel free to use it for personal or commercial projects.