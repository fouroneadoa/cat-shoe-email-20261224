"""Write the one-line excuse entry to entry.txt in the output directory."""

import os

ENTRY = (
    "Sorry I'm late, Ms. Patel \u2014 Mochi's on both warm shoes since 8:04, "
    "unblinking; she sighs at me like I'm the 9 a.m. meeting that could've "
    "been an email."
)

MAX_CHARS = 159


def output_dir():
    """MAKEFUN_OUTPUT_DIR takes priority, with OUT_DIR as the fallback."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"


def validate(entry):
    """The entry must be a single line of 1 to MAX_CHARS characters."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    return entry


def main():
    entry = validate(ENTRY)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")


if __name__ == "__main__":
    main()
