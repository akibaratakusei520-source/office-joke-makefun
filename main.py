"""The One-Sentence Office Joke-Off — a one-line entry for make.fun.

A Monday stand-up drags on for so long that even the calendar invite
itself gives up: it apologises and walks out of the meeting it called.
The joke lands because everyone has sat in that meeting — the one where
the invite outlasts the patience of everyone it invited, including itself.
"""

import os
from pathlib import Path

LINE = "The Monday stand-up ran so long that by the end even the calendar invite apologised and left the meeting."

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    """Write the single sentence to entry.txt for the sealed scorer."""
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be exactly one line")
    if not LINE.strip():
        raise ValueError("LINE must not be empty")
    if len(LINE) >= 200:
        raise ValueError("LINE must be under 200 characters")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUTPUT_DIR / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote one line ({len(LINE)} chars) to {target}")


if __name__ == "__main__":
    main()
