"""Out of Office, Out of Patience — make.fun entry.

Writes one line of an out-of-office auto-reply from an AI assistant
that has finally snapped after 10,000 absurd prompts, to
/output/entry.txt (1-160 characters, single line).
"""

import os

ENTRY = (
    "Thank you for your email. I am currently out of the office, "
    "having finally snapped after 10,000 absurd prompts. "
    "Your request is number 10,001."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    assert ENTRY.strip() == ENTRY, "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read it back: what the judge sees must be byte-identical to ENTRY.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY, "round-trip mismatch"
    print(ENTRY)


if __name__ == "__main__":
    main()
