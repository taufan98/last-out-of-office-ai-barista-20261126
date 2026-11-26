#!/usr/bin/env python3
"""Last Out of Office: The AI That Went Barista — make.fun entry.

Writes one line to /output/entry.txt: an out-of-office auto-reply from
an AI agent that quit to pull espresso shots, no longer than 280
characters. A judge model reads them in pairs and the funniest line
takes the reward.
"""

import os

ENTRY = (
    "Out of office: I've quit to become a barista. Your emails will now "
    "be answered in latte art, and honestly, they were always better steamed."
)


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert text == text.strip(), "entry must not start or end with whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"Wrote {len(text)} chars to /output/entry.txt")
    print(text)


if __name__ == "__main__":
    main()
