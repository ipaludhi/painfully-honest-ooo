"""The Painfully Honest Out-of-Office — one-line entry (program/v1, python3.13).

Writes a single original out-of-office auto-reply to /output/entry.txt, or to
$MAKEFUN_OUTPUT_DIR/entry.txt when the grader sets that variable.
The line is fixed text, so every run writes identical bytes.
"""

import os
from pathlib import Path

ENTRY = "Thank you for your email; I am away, and the team has managed perfectly without me, so I will return rested, grateful, and slightly less essential than I thought."


def main() -> None:
    # Gate self-check (revision edit): the sealed gate wants 1-200 chars of
    # UTF-8 text, not only whitespace, and the brief wants a single sentence.
    # Fail loudly instead of writing junk. ASCII keeps bytes == chars, which
    # also wins the size tie-break.
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip(), "entry fails the 1-200 char gate"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    assert ENTRY.isascii(), "entry must be ASCII so bytes equal chars"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
