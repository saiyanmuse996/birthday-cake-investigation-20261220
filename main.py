"""One-line excuse for forgetting a birthday: final-round entry.

Angle chosen after eight candidates: the gift that never left the
online cart. Everyone recognises the failure -- chosen, admired,
almost bought -- and the escalation is the joke: it sat there so
long that the website sent the gift itself a birthday card instead
of the person it was meant for. Concrete, modern, sheepish, and
none of the earlier rounds' machinery: no snoozed reminder, no
3 a.m. remembering, no cake investigation, no stranger named Greg,
no private celebration nobody was invited to.

The runner-up was celebrating in a timezone where it was still
yesterday and having customs confiscate the birthday at the
border; the cart won because the failure is more human and the
card landing on the wrong recipient is the cleaner final beat.
"""

import os
import sys

# Gate: /output/entry.txt, UTF-8, one line, 1..200 characters.
ENTRY = (
    "Sorry: your gift is still in my online cart, where it has been "
    "'almost bought' so long the website sent it a birthday card "
    "instead of you."
)
MIN_CHARS = 1
MAX_CHARS = 200


def validate(text):
    """Refuse anything the gate would refuse, before writing."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, gate is 1..200")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must stay on exactly one line")
    if text != text.strip():
        raise SystemExit("entry must not carry stray whitespace")
    return text


def write_entry(text):
    """Write to /output when the harness provides it, else ./output."""
    for folder in ("/output", "output"):
        try:
            os.makedirs(folder, exist_ok=True)
            target = os.path.join(folder, "entry.txt")
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(text + "\n")
            return target
        except OSError:
            continue
    raise SystemExit("no writable output folder found")


def main(argv=None):
    line = validate(ENTRY)
    path = write_entry(line)
    print(f"wrote {path}: {len(line)} of {MAX_CHARS} chars")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
