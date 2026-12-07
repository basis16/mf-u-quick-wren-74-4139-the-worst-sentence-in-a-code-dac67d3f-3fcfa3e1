"""The worst sentence in a code review: one line, written to /output/entry.txt."""

from pathlib import Path

LINE = "I approved the PR because it said 'tiny fix' and I didn't have the energy to scroll through 400 lines to find out what it actually does."

if __name__ == "__main__":
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
