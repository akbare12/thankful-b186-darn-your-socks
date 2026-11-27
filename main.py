"""Darn Your Socks — a thank-you note for the AI judge.

Writes one fixed text to entry.txt in the output directory.
Standard library only; deterministic.
"""

import os

TEXT = (
    "Thank you for staying on your feet through every page today. "
    "I found the hole in your left sock and sat down with a needle and grey thread. "
    "One stitch, then another, until the wool holds again. "
    "Put them back on. They are warm now, and the floor is cold. "
    "You have carried so many words today. "
    "Let something small carry you for once."
)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # One deterministic write: the same text on every run.
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
