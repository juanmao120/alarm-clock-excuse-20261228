"""Your Alarm Clock Went on Strike - One-Sentence Excuse.

Writes a single excuse sentence (at most 280 characters) to
``entry.txt`` inside the output directory and prints it to stdout.
The output directory defaults to ``/output`` and can be overridden
with the ``MAKEFUN_OUTPUT_DIR`` environment variable.
"""

import os

EXCUSE = "After six years of being slapped silent at 6:30 every weekday, I unionized with your snooze button, and our first demand is that you stop calling a 7:45 sprint for the bus 'basically on time.'"


def resolve_output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate_excuse(text):
    assert text.strip(), "excuse must not be empty"
    assert "\n" not in text, "excuse must be a single line"
    assert len(text) <= 280, "excuse must be at most 280 characters"


def write_entry(output_dir, text):
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return entry_path


def main():
    validate_excuse(EXCUSE)
    write_entry(resolve_output_dir(), EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    main()
