#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes the clock's one-line resignation letter to the output directory:
  - resignation.txt  (the line itself, exactly one line)
  - resignation.json (the line plus its character count)

Python standard library only. No network, no input files.
"""

import json
import os

LINE = (
    "I hereby resign, effective at sunrise: six years of flawless 6 a.m. "
    "service, 2,190 snoozes, zero thank-yous \u2014 I leave the job to the "
    "rooster, who at least gets breakfast for his trouble."
)

MAX_CHARS = 199


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("resignation must be a single line")
    if len(LINE) > MAX_CHARS:
        raise ValueError(
            f"resignation is {len(LINE)} characters, over the {MAX_CHARS} limit"
        )

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    txt_path = os.path.join(out_dir, "resignation.txt")
    with open(txt_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(txt_path, 0o644)

    json_path = os.path.join(out_dir, "resignation.json")
    with open(json_path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(
            {"resignation": LINE, "characters": len(LINE), "lines": 1},
            f,
            ensure_ascii=False,
            indent=2,
        )
        f.write("\n")
    os.chmod(json_path, 0o644)

    print(LINE)
    print(f"({len(LINE)} characters, 1 line)")


if __name__ == "__main__":
    main()
