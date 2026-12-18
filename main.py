"""Cat out-of-office entry.

The joke: a formal auto-reply voice promises urgent matters will be
handled "in order of importance" -- except the assistant on duty is a
cat asleep on the keyboard, so "handling" means knocking things off
the counter, prioritized the way cats prioritize everything.
"""

import os

ENTRY = (
    "Out of office until the human returns: I am asleep on their "
    "keyboard, and all urgent matters will be knocked off the counter "
    "in order of importance."
)


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.endswith("."), "entry must end with a period"
    assert len(ENTRY) <= 280, "entry must be at most 280 characters"

    try:
        os.makedirs("/output", exist_ok=True)
        output_path = "/output/entry.txt"
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        # Fallback for restricted environments where /output is not
        # writable: still produce the entry next to the program.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
