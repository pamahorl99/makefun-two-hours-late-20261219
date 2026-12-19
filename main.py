#!/usr/bin/env python3
"""Write one flustered text to the boss after waking up two hours late.

Candidates considered:
- Cat sat on my face and I treated her like a snooze button (cute, but
  cat-as-alarm is a fairly stock excuse).
- Woke up in yesterday's shirt holding a toothbrush like a weapon
  (good visual, weaker excuse).
- Dreamed I was already at work and did my shift (relatable oversleep
  panic, fresh, and reads like a real panicked text). Picked this one,
  then sharpened the ending: "nobody woke me" blamed coworkers and fell
  flat, while "clocked out in real life" is the ridiculous detail that
  lands the joke and keeps it self-deprecating.
"""

import os
from pathlib import Path

LINE = (
    "Boss, SO sorry, just woke up two hours late. "
    "I dreamed I was at work, did my shift, clocked out in real life. "
    "Sprinting in!"
)


def output_path() -> Path:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return Path(out_dir) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("./entry.txt")


def main() -> None:
    assert len(LINE) <= 180, f"line is {len(LINE)} chars, gate is 180"
    assert len(LINE.split()) <= 25, f"line is {len(LINE.split())} words, max is 25"
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        path.parent.chmod(0o755)
    except OSError:
        pass
    path.write_text(LINE + "\n", encoding="utf-8")
    path.chmod(0o644)
    print(LINE)


if __name__ == "__main__":
    main()
