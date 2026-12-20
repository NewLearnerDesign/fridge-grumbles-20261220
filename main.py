#!/usr/bin/env python3
"""What the fridge grumbles at 2 AM (max 139 chars).

Judge-first: cold voice taking stock, specific 2 AM behaviour,
twist at the end. Writes entry.txt to the grader output dir
when set, else next to this file.
"""
import os

LINE = (
    "2 AM again: you opened me four times, took nothing, "
    "and somehow I'm the one who's empty."
)
assert len(LINE) <= 139, len(LINE)


def main():
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR")
               or os.environ.get("OUTPUT_DIR"))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        targets = [os.path.join(out_dir, "entry.txt"),
                   os.path.join(out_dir, "line.txt")]
    else:
        here = os.path.dirname(os.path.abspath(__file__))
        targets = [os.path.join(here, "entry.txt")]
    for path in targets:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
