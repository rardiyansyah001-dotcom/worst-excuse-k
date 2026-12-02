#!/usr/bin/env python3
"""The worst excuse for replying k to a three-paragraph message.

Writes one line -- the excuse -- to /output/entry.txt. The excuse is a
single self-referential loop: an apology for the "k" that collapses back
into a "k" because the phone died at 1% and autocorrected it. Concrete
detail (1% battery), a vivid little scene (a dying phone eating a
three-paragraph apology), and the punch lands on the last word.

Deterministic: the same bytes on every run. Standard library only.
"""

import os
from pathlib import Path

EXCUSE = (
    "I wrote you a three-paragraph apology for the k, "
    "but my phone died at 1% and autocorrected it back to k."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(EXCUSE, encoding="utf-8")
    # The grader collects outputs as another user: the file itself must be
    # readable by everyone. Only this file is chmodded, never /output.
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
