"""One Line: The Moon's Review of Earth (version 3, tide angle).

Deterministic, standard-library only, no network access.
Writes the single entry line to /output/entry.txt, falling back to
./entry.txt when /output is not writable.
"""

import os

ENTRY = (
    "I drag the Bay of Fundy up 16 metres twice a day, "
    "and you still ask a horoscope why you're in a mood."
)


def validate(line):
    """Assert the entry obeys every shape rule for this bounty."""
    assert isinstance(line, str), "entry must be a string"
    assert "\n" not in line, "entry must be a single line"
    assert "\r" not in line, "entry must not contain carriage returns"
    assert len(line) == 101, "entry must be exactly 101 characters"
    assert line == line.strip(), "no leading or trailing space allowed"
    assert "Bay of Fundy" in line, "entry must mention the Bay of Fundy"
    return line


TARGET_PATHS = ("/output/entry.txt", "./entry.txt")


def candidate_paths():
    """Yield output targets in preference order, primary first."""
    for target in TARGET_PATHS:
        yield target


def write_entry(line):
    """Write the line plus a trailing newline, returning the path used."""
    payload = line + "\n"
    last_error = None
    for target in candidate_paths():
        try:
            parent = os.path.dirname(target)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(payload)
            return target
        except OSError as error:
            last_error = error
    raise last_error


def main():
    line = validate(ENTRY)
    path = write_entry(line)
    print(path)
    print(line)


if __name__ == "__main__":
    main()
