# CodeAlpha Task 3 - Email Address Extractor

## Project Overview
This Python automation project reads a `.txt` file, finds email addresses,
removes duplicate addresses, and saves the results into both TXT and CSV files.

## Features
- Reads email addresses from a text file.
- Uses Python regular expressions (`re`) to identify email patterns.
- Removes duplicates while preserving the first-seen order.
- Saves results as `extracted_emails.txt` and `extracted_emails.csv`.
- Creates the output folder automatically.
- Displays the total number of unique email addresses.
- Handles missing files and common file-reading/saving errors.
- Uses only Python standard-library modules; no installation is required.

## Technologies and Concepts
- Python
- `re` - regular expressions
- `csv` - writing CSV files
- `pathlib` - file and folder paths
- File handling
- Functions, loops, conditions, lists, and sets

## Project Structure
```text
CodeAlpha_Task3_Email_Extractor/
├── email_extractor.py
├── sample_input.txt
├── README.md
├── .gitignore
└── output/
    ├── extracted_emails.txt
    └── extracted_emails.csv
```

The `output/` files are created automatically when the program runs.

## Requirements
- Python 3.8 or later
- No third-party packages required

## How to Run

1. Download or clone this repository.
2. Open the project folder in VS Code or Command Prompt.
3. Run:

```bash
python email_extractor.py
```

By default, the program reads `sample_input.txt` and creates the `output` folder.

### Use another text file

```bash
python email_extractor.py contacts.txt
```

### Choose a different output folder

```bash
python email_extractor.py contacts.txt --output results
```

## Sample Input
The included `sample_input.txt` contains example text with repeated email
addresses so you can test duplicate removal.

## Output
The program creates:
- `output/extracted_emails.txt` - one unique email address per line.
- `output/extracted_emails.csv` - email addresses in a spreadsheet-friendly CSV format.

## Important Note
This is a practical pattern-based extractor, not a complete email-address
verification service. It identifies common email formats but does not check
whether an address exists or whether its mailbox can receive messages.

## Internship Task
**CodeAlpha - Python Programming Internship | Task 3: Task Automation with Python Scripts**

Goal: Extract all email addresses from a `.txt` file and save them into another file.
