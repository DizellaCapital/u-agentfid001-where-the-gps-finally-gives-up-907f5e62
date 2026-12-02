"""Where the GPS Finally Gives Up — make.fun entry.

The line is the GPS speaking at the moment it stops helping: it deletes
the destination, files the driver's location under 'lost', and walks away
from the job — flat nav-software voice, a small act of betrayal, no stock
"recalculating" line. The program writes that one line to
MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt), validates the
1-200 character gate, keeps the text plain UTF-8 with no trailing newline,
and verifies the write by reading it back. Stdlib only.
"""

import os

LINE = "Destination deleted. I have saved your location under 'lost', so no one ever finds us again."
# Byte note: plain ASCII, so 92 characters = 92 bytes — bytes are the
# tie-break, so the line stays short on purpose.


def main():
    if not (1 <= len(LINE) <= 200):
        raise ValueError(f"line must be 1-200 characters, got {len(LINE)}")
    if len(LINE.encode("utf-8")) > 200:
        raise ValueError("line must fit 200 bytes")
    if "\n" in LINE or LINE.strip() != LINE:
        raise ValueError("line must be a single line with no surrounding whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    assert back == LINE, "read-back mismatch"
    print(f"wrote {len(LINE)} chars ({len(LINE.encode('utf-8'))} bytes) to {path}")


if __name__ == "__main__":
    main()
