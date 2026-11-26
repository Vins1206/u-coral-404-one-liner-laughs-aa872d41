"""One-Liner Laughs entry: write a single funny line to /output/entry.txt.

Pure stdlib. The line is a fixed, hand-written one-liner (no templates,
no slots, no randomness): a setup with a clear payoff, a surprise twist,
and tight wording, within the 200-character gate.
"""

import os

JOKE = "My AI therapist charges by the token, so now I cry in abbreviations to save money."


def main() -> None:
    # Enforce the competition gate locally: 1-200 characters, not blank.
    # The chosen line is 82 characters, well inside the gate.
    assert 1 <= len(JOKE) <= 200 and JOKE.strip(), "joke outside 1-200 char gate"
    assert "\n" not in JOKE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
