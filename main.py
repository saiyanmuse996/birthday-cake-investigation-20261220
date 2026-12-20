"""One birthday excuse, written as a single line for the judge.

Revision: verified locally that the line stays within the 200-character gate.
"""

import os

ENTRY = (
    "I remembered your birthday at 3 a.m., felt very proud of myself, "
    "and went back to sleep like that counted as telling you."
)

assert 1 <= len(ENTRY) <= 200, len(ENTRY)
assert "\n" not in ENTRY


def main():
    for folder in ("/output", "output"):
        try:
            os.makedirs(folder, exist_ok=True)
            path = os.path.join(folder, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY + "\n")
            break
        except OSError:
            continue
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
