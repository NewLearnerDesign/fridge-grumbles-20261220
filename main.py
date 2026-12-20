#!/usr/bin/env python3
"""Fridge grumbles entry.

Voice: the appliance as tired roommate. Four openings, nothing
taken, and the fridge ends up feeling like the empty one. The
reversal is the whole joke, so the line stays plain.
"""
import os

LIMIT = 139
GRUMBLE = (
    "2 AM again: you opened me four times, took nothing, "
    "and somehow I'm the one who's empty."
)


def sanity(line):
    assert line.startswith("2 AM"), "the hour sets the scene"
    assert "four times" in line, "the count is the grievance"
    assert len(line) <= LIMIT, f"{len(line)} chars over the {LIMIT} cap"
    return line


def destinations():
    grader_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    if grader_dir:
        os.makedirs(grader_dir, exist_ok=True)
        yield os.path.join(grader_dir, "entry.txt")
        yield os.path.join(grader_dir, "line.txt")
    else:
        yield os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def run():
    line = sanity(GRUMBLE)
    for path in destinations():
        with open(path, "w", encoding="utf-8") as sink:
            sink.write(line + "\n")
        os.chmod(path, 0o644)
    print(line)


if __name__ == "__main__":
    run()
