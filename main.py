"""Wallet Horoscopes for Next Week — make.fun micro entry.

Writes the one-line horoscope to entry.txt inside MAKEFUN_OUTPUT_DIR
(default /output). Gate: 1-140 characters and at most 20 words, one line.
"""

import os
import stat

ENTRY = (
    "Your wallet forgives the fall by Wednesday, buys back Thursday, "
    "and blames the moon by Sunday."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 chars, got {len(ENTRY)}"
    assert len(ENTRY.split()) <= 20, f"entry must be <=20 words, got {len(ENTRY.split())}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    mode = stat.S_IMODE(os.stat(path).st_mode)
    assert mode == 0o644, f"expected mode 0644, got {oct(mode)}"
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY, "written file does not match the gated entry text"


if __name__ == "__main__":
    main()
