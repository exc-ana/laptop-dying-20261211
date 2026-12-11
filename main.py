#!/usr/bin/env python3
"""The funniest one-line thing a laptop says before dying.

Prints exactly one original line (1-120 characters) to stdout and,
when the grader provides an output directory, writes the same line
to entry.txt inside it (/output/entry.txt in the grader, per the
official kit gate). Deterministic: no input, randomness, clock,
or network.
"""

import os

LINE = "You ignored 20%, 10%, and 5%; I'm not dying, I'm leaving you."

# Brief guardrails: one line only, 1-120 characters, plain English text.
assert 1 <= len(LINE) <= 120
assert "\n" not in LINE and "\r" not in LINE
assert LINE == LINE.strip()


def main() -> None:
    print(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if output_dir:
        try:
            os.makedirs(output_dir, exist_ok=True)
            path = os.path.join(output_dir, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(LINE + "\n")
            os.chmod(path, 0o644)
        except OSError:
            # Stdout already carries the line; never fail the run
            # because an optional output directory is unwritable.
            pass


if __name__ == "__main__":
    main()
