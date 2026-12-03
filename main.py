"""The worst excuse for replying "k" to a three-paragraph message.

The joke: after one long paragraph the sender's thumbs supposedly go
on strike like picketing workers, and the single letter "k" is the
scab — the one strikebreaker willing to cross the picket line and
show up for work. A whole heartfelt message, answered by one
scab letter.
"""

import os

LINE = "Sorry \u2014 my thumbs went on strike after paragraph one, and k was the only scab willing to cross the picket line."

assert 1 <= len(LINE) <= 280, f"line length {len(LINE)} outside 1-280"
assert "\n" not in LINE, "sealed gate requires a single line"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if os.path.exists(out_dir) and not os.path.isdir(out_dir):
        raise NotADirectoryError(out_dir)
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(entry_path, "r", encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt on disk does not match the excuse"
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
