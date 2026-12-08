"""The Office One-Liner Open — make.fun entry.
Competition: u-anhtan7d123-the-office-one-liner-open-0f603e8f
The program writes one office-life joke into entry.txt.
"""

from os import environ
from pathlib import Path

# The printer chooses its jam by your deadline: paper, or the
# emotional support kind.
ENTRY_TEXT = "Our office printer has two settings: 'paper jam' and 'emotional support jam', and it chooses based on your deadline.\n"


# Fixed text only: the output never changes between runs.

def write_entry() -> None:
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        folder.mkdir(parents=True, exist_ok=True)
        destination = folder / "entry.txt"
        destination.write_text(ENTRY_TEXT, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
