#!/usr/bin/env python3
"""Make the AI Judge Laugh (u-alfasurya91) — entry writer.

Writes one single-line office-life joke to /output/entry.txt.
Deterministic: no randomness, no network, no clock. The joke text is a
fixed constant, so every run produces byte-identical output.
"""

import os

ENTRY = "I put 'as per my last email' in my will so my family knows exactly how passive-aggressive I was."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Verify what landed on disk matches the constant exactly.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "written entry differs from the constant"
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
