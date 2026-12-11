"""Inbox Zero, Interrupted — make.fun entry for Restart Required to Update:
The Honest One-Line Popup.

Writes one line (168 characters) to /output/entry.txt:
the popup picks the one moment the user finally reached inbox zero,
and the streak dies with the tabs.
"""

import os

LINE = "Restart required to install updates: we noticed you finally reached inbox zero, and we can't let that stand. Restarting in 10 minutes — your streak dies with your tabs."

# Gate: the entry must be 1..199 characters of non-blank UTF-8 text.
assert 1 <= len(LINE) <= 199 and LINE.strip(), "entry line outside the gate"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
