#!/usr/bin/env python3
"""Write the 3 A.M. outage status line.

The line is deliberately plain before it is funny: it says production
is down, names the faulty deploy as the identified cause, and states
that a rollback is underway without claiming the fix has landed. The
closing joke is specific to the hour -- a deploy that only ever passed
tests nobody was awake to witness.
"""

import os

# 130 characters: status first, cause and action next, punchline last.
STATUS_LINE = (
    "3 A.M.: production is down, faulty deploy identified, "
    "rollback underway \u2014 it passed every test except one "
    "where anybody was awake."
)


def write_entry() -> str:
    """Write the line plus a newline, preferring /output/entry.txt."""
    # Gate guard: the sealed scorer accepts 1-140 characters, one line.
    if not 1 <= len(STATUS_LINE) <= 140 or "\n" in STATUS_LINE:
        raise ValueError(f"status line breaks the gate: {len(STATUS_LINE)} chars")
    payload = STATUS_LINE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(payload)
        return "/output/entry.txt"
    except OSError:
        # Local runs may not have a writable /output; fall back beside cwd.
        with open("./entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(payload)
        return "./entry.txt"


if __name__ == "__main__":
    write_entry()
