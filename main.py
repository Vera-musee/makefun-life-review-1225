"""Entry for make.fun bounty "Funniest One-Line Review of Your Own Life in 2026".

Writes the one-line review to $OUTPUT_DIR/entry.txt (default /output).
"""

import os

LIMIT = 200
LINE = "Three stars: a bold but uneven sequel where the hero mistakes proximity to success for achievement, and the gym membership is his most ambitious unfinished project."


def output_path():
    """Resolve the entry.txt path, creating its parent directory."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, "entry.txt")


def main():
    assert len(LINE) <= LIMIT, f"line is {len(LINE)} chars, limit is {LIMIT}"
    with open(output_path(), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
