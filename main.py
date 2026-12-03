#!/usr/bin/env python3
"""Write the cat's one-star review to /output/entry.txt.

The review is a house cat's verdict on its owner's work-from-home setup:
a keyboard grievance with an ownership-reversal punchline. Stdlib only.
"""
import os

ENTRY = ("One star. He types on my keyboard all day, then acts shocked "
         "when I sit on it. I live here. He merely works here.")


def main():
    text = ENTRY
    assert 1 <= len(text) <= 130, "entry must be 1-130 chars"
    assert text.strip(), "entry must not be only whitespace"
    # Judge criterion 4: a concrete home-office detail must be named.
    assert "keyboard" in text, "entry must name a concrete detail"
    assert text.endswith("."), "entry must end on its punchline"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    mode = os.stat(path).st_mode & 0o777
    assert mode == 0o644, "output mode %s != 0644" % oct(mode)
    print("wrote %s: %d chars, %d words" % (path, len(text), len(text.split())))


if __name__ == "__main__":
    main()
