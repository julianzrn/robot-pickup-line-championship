"""Entry for make.fun competition: u-jolly-fox-32-the-robot-pickup-line-championship-3c177b1b.

Running this program writes the entry line to /output/entry.txt.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

SYMPTOM = "I don't have a heartbeat, but my cooling fan just sped up, "
DIAGNOSIS = "and according to my diagnostics that's the same thing."

ENTRY = SYMPTOM + DIAGNOSIS


def write_entry(text: str, path: Path) -> None:
    """Write *text* to *path* as UTF-8, with no trailing newline."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main() -> None:
    """Write the entry line to the fixed output path."""
    write_entry(ENTRY, OUTPUT_PATH)


if __name__ == "__main__":
    main()
