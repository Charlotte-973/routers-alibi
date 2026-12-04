#!/usr/bin/env python3
"""The Router's Alibi — make.fun entry.

Writes one funny line, spoken in the voice of a WiFi router explaining
why it dropped the connection at exactly the wrong moment, to
/output/entry.txt. Stdlib only, deterministic.
"""

import os

LINE = (
    "Dear judge, I dropped the call just as you were about to sound "
    "brilliant \u2014 I couldn't let your boss find out you're the smart one."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
