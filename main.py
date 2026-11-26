"""Funniest One-Line Out-of-Office Reply — the auto-reply, honestly.

The bounty asks for the funniest one-line out-of-office email reply,
at most 160 characters. The reply below drops the usual polite fiction
and tells the truth with a straight face: I am out, I am out of
patience too, and your email will be ignored in the order it arrived —
which is, after all, a queuing policy.

Running this program writes the reply to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when that variable is unset).
"""

import os
from pathlib import Path

ENTRY = (
    "I'm out of office and out of patience — "
    "your email will be ignored in the order it was received."
)


def get_entry() -> str:
    """Return the reply exactly as it should be judged."""
    return ENTRY


def write_entry() -> Path:
    """Write the reply to entry.txt with no trailing newline."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(get_entry(), encoding="utf-8")
    return target


def main() -> None:
    target = write_entry()
    print(f"Wrote {len(get_entry())} characters to {target}")


if __name__ == "__main__":
    main()
