"""Birthday excuse, delivered as exactly one sheepish line.

Final-round rewrite: the gift never left the online cart, and it sat
there 'almost bought' so long that the website sent the gift itself
a birthday card instead of the person. Concrete, modern, human.
"""

import os

LINE = (
    "Sorry: your gift is still in my online cart, where it has been "
    "'almost bought' so long the website sent it a birthday card instead of you."
)
MAX_CHARS = 200  # entry is 138 chars; runner-up was timezone/customs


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
