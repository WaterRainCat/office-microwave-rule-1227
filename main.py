#!/usr/bin/env python3
"""Write one ultra-polite office microwave rule to the output directory.

The line is fixed so two grading runs produce byte-identical output.
It is inside the 160-character gate: a loving plea to cover lunch,
because the microwave ceiling already holds enough splattered curry
in its permanent collection.
"""
import os

LINE = (
    "With love, dearest lunch artist: kindly cover your masterpiece "
    "— our microwave ceiling's permanent collection of splattered "
    "curry is closed to donations."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
