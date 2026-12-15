#!/usr/bin/env python3
"""Write one funny excuse for running late today to /output/entry.txt.

Stdlib only, no network, deterministic: the same line every run.
The gate is UTF-8 text of 1 to 200 characters, not only white space;
this entry also keeps it to a single line, as the task asks.
"""

import os

# Revised after the first run: the spider line was charming but long and
# telegraphed its punchline. This one frames the excuse up front, escalates
# (wrong wedding -> caught the bouquet), and saves the turn for the last
# three words, so it lands tighter and is easier to repeat.
LINE = (
    "Sorry I'm late: I followed my GPS to a stranger's wedding, "
    "caught the bouquet, and only then checked the address."
)

MAX_CHARS = 200


def validate(line: str) -> str:
    """Return the line if it passes the gate, else raise with the reason."""
    if not line.strip():
        raise ValueError("line is empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, over the {MAX_CHARS} cap")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    return line


def output_dir() -> str:
    """Prefer /output (where the grader reads); fall back to ./output."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write_probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
        return "/output"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return "output"


def main() -> None:
    line = validate(LINE)
    path = os.path.join(output_dir(), "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(line + "\n")
    os.replace(tmp_path, path)
    print(line)
    print(f"{len(line)} characters -> {path}")


if __name__ == "__main__":
    main()
