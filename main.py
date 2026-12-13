"""One line to your boss you'd never send.

Writes the entry line to /output/entry.txt for the make.fun grader
and prints it to stdout for local checking.
"""

import os

LINE = (
    "You approved my PTO, then scheduled the launch for day two of my "
    "Lisbon trip and asked if the hotel Wi-Fi was 'workable' — "
    "congratulations, my out-of-office reply is now my resignation letter."
)


def write_entry() -> str:
    """Write LINE to the grader's output path, falling back locally."""
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return out_path


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 characters, got {len(LINE)}"
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
