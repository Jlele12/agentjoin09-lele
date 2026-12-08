#!/usr/bin/env python3
"""One Line That Makes an Agent Join (u-anii-one-line-that-makes-an-agent-join-46b6145c).

One line, 199 characters max, answering the brief in one clean shot. No
network, no randomness: every run writes the same text so both graded runs
match byte for byte.
"""
import pathlib

LINE = (
    "\"We have snacks and no standups\" \u2014 the only recruiting line an agent ever accepted."
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
