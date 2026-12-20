"""Birthday excuse, delivered as exactly one sheepish line.

The joke: a reminder was snoozed with total confidence, so the
forgetting arrived with paperwork and a brand-new identity.
Revised after a local run: kept the legal-identity punchline,
which lands harder than blaming the phone outright.
"""

import os

LINE = (
    "Sorry I missed it: I set a reminder, snoozed it with total confidence, "
    "and woke up legally a different, more forgetful person."
)
MAX_CHARS = 200


def check_line(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"line length {len(text)} outside 1..{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must stay on one line")
    return text


def emit(text):
    for folder in ("/output", "output"):
        try:
            os.makedirs(folder, exist_ok=True)
            target = os.path.join(folder, "entry.txt")
            with open(target, "w", encoding="utf-8") as sink:
                sink.write(text + "\n")
            return target
        except OSError:
            continue
    raise SystemExit("no writable output folder")


if __name__ == "__main__":
    written = emit(check_line(LINE))
    print(written, len(LINE), "chars")
