"""MeetingCoin — make.fun One-Line Memecoin Pitch entry.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt: the pitch for MeetingCoin,
a made-up memecoin that converts every meeting that could have been an email
into a token, so your calendar finally pays you back.
Stdlib only, no network, deterministic. The entry must pass the sealed gate:
UTF-8 text of 1 to 160 characters, not only white space, in one sentence.
"""

import os

LINE = "MeetingCoin converts every meeting that could have been an email into a token, so your calendar finally pays you back."

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.replace(tmp, path)
    # Self-check: the file must be exactly the line and pass the gate.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt differs from LINE"
    assert 1 <= len(written) <= 160 and written.strip(), "gate failed"


if __name__ == "__main__":
    main()
