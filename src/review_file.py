import sys
from pathlib import Path

from ai_client import review_code_string


def main() -> None:
    """
    Entry point for the CLI code review tool.
    Reads a file path from the command line, sends its contents for review and prints the result.
    """
    if len(sys.argv) < 2:
        print("Usage: python -m review_file <path_to_code_file.py>")
        sys.exit(1)

    file_path = Path(sys.argv[1])

    if not file_path.exists():
        print(f"Error: File not found: {file_path}")
        sys.exit(1)

    try:
        code = file_path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        print(f"Error: Could not read file as UTF-8 text: {file_path}")
        sys.exit(1)

    print(f"Reviewing file: {file_path}\n{'=' * 80}\n")

    review = review_code_string(code=code, language="python")

    print(review)


if __name__ == "__main__":
    main()
