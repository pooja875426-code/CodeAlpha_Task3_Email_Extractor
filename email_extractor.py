"""
CodeAlpha Task 3 - Email Address Extractor
Reads a text file, extracts valid-looking email addresses, removes duplicates,
and saves the results as TXT and CSV files.

Run:
    python email_extractor.py
    python email_extractor.py sample_input.txt
    python email_extractor.py my_text.txt --output results
"""

import re
import csv
import argparse
from pathlib import Path


# A practical pattern for extracting common email address formats.
EMAIL_PATTERN = re.compile(
    r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
)


def extract_emails(text):
    """Return unique email addresses in the order they first appear."""
    found = EMAIL_PATTERN.findall(text)

    unique_emails = []
    seen = set()

    for email in found:
        normalized = email.lower()
        if normalized not in seen:
            seen.add(normalized)
            unique_emails.append(email)

    return unique_emails


def save_as_txt(emails, output_path):
    """Save one email address per line in a TXT file."""
    with output_path.open("w", encoding="utf-8") as file:
        if emails:
            file.write("\n".join(emails) + "\n")
        else:
            file.write("No email addresses found.\n")


def save_as_csv(emails, output_path):
    """Save email addresses in a CSV file."""
    with output_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Email Address"])
        for email in emails:
            writer.writerow([email])


def main():
    parser = argparse.ArgumentParser(
        description="Extract email addresses from a TXT file."
    )
    parser.add_argument(
        "input_file",
        nargs="?",
        default="sample_input.txt",
        help="Path to the text file (default: sample_input.txt)",
    )
    parser.add_argument(
        "--output",
        default="output",
        help="Folder where result files will be saved (default: output)",
    )
    args = parser.parse_args()

    input_path = Path(args.input_file)
    output_dir = Path(args.output)

    if not input_path.is_file():
        print(f"Error: Input file not found: {input_path}")
        print("Place sample_input.txt in this folder or provide a valid file path.")
        return

    try:
        text = input_path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        print("Error: The input file must be a UTF-8 text file.")
        return
    except OSError as error:
        print(f"Error while reading the file: {error}")
        return

    emails = extract_emails(text)

    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        txt_path = output_dir / "extracted_emails.txt"
        csv_path = output_dir / "extracted_emails.csv"

        save_as_txt(emails, txt_path)
        save_as_csv(emails, csv_path)
    except OSError as error:
        print(f"Error while saving results: {error}")
        return

    print("\n========== EMAIL EXTRACTOR ==========")
    print(f"Input file       : {input_path}")
    print(f"Unique emails    : {len(emails)}")
    print(f"TXT result       : {txt_path}")
    print(f"CSV result       : {csv_path}")

    if emails:
        print("\nExtracted email addresses:")
        for number, email in enumerate(emails, start=1):
            print(f"{number}. {email}")
    else:
        print("\nNo email addresses were found.")

    print("\nTask completed successfully!")


if __name__ == "__main__":
    main()
