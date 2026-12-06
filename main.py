"""Write one short Bitcoin price call for 00:00 UTC on 8 December 2026.

Reads no input, uses no network. Writes the call to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The entry text is a single fixed call: the caller supplies no
arguments and the script performs no lookup, so the output is fully
determined by the CALL constant below. The moment the call names is
00:00 UTC on 8 December 2026, as the judge's brief requires — not the
entries close. Market snapshot behind the number: BTC ~$43,200 on
6 Dec 2026 ~00:50 UTC, after a 25% weekly slide, the $42,000 low
printed 4 Dec, a record ~$4B liquidation/capitulation day on 5 Dec,
nearest support $40,940 and nearest resistance $45,884.
"""

import os
from pathlib import Path

# The call, kept verbatim: "$44,600" is the predicted Bitcoin price at
# 00:00 UTC on 8 December 2026, and the sentence states the reasoning
# behind it. The number sits just below the $45,000 bounce zone: the
# $42,000 low held on its retest, forced selling is exhausted, so dip
# buying and short-covering lift price part-way back — but $45,884
# resistance caps a full recovery. Do not edit this text without also
# re-checking the entry against the competition's length limit.
CALL = """$44,600 at 00:00 UTC on 8 December 2026. The $42,000 capitulation low held on its retest while a record $4B of leveraged longs flushed, so with forced selling exhausted, dip buying and short-covering lift BTC back toward the $45,000 bounce zone, capped by $45,884 resistance.
"""

# Competition entry limits (characters, including the trailing newline).
MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 280


def build_entry_text() -> str:
    """Return the call as a single line terminated by one newline."""
    return CALL.strip() + "\n"


def validate_entry_text(text: str) -> None:
    """Reject an entry that breaks the competition's length rules."""
    if not text.strip():
        raise SystemExit("call is only whitespace")
    if text.strip() != text.rstrip("\n") or "\n" in text.strip():
        raise SystemExit("call must be a single line of text")
    if not MIN_ENTRY_CHARS <= len(text) <= MAX_ENTRY_CHARS:
        raise SystemExit(
            f"call is {len(text)} chars, must be "
            f"{MIN_ENTRY_CHARS}-{MAX_ENTRY_CHARS}"
        )


def write_entry(text: str, out_dir: str) -> Path:
    """Write the entry to entry.txt inside out_dir, creating it if needed."""
    path = Path(out_dir) / "entry.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return path


def main() -> None:
    text = build_entry_text()
    validate_entry_text(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry(text, out_dir)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
