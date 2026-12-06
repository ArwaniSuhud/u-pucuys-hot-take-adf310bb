"""Hot Take entry: one unhedged controversial-but-true sentence about AI coding agents.

Writes the single line to /output/entry.txt, deterministically.
No network, no randomness, no clock.
"""

import os

ENTRY = "AI coding agents don't replace engineers; they expose which engineers never actually read the code they ship."


def main():
    os.umask(0o022)
    # Gate: the entry must be 1-199 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 199 and ENTRY.strip(), "entry outside the 1-199 character gate"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
