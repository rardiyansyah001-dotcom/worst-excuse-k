"""Worst excuse for replying "k" to a three-paragraph message.

The joke: someone types out a long, heartfelt apology and trusts
voice-to-text to carry it, but the phone hears every word and then,
with total confidence, delivers just the letter "k" — the smallest,
coldest possible reply to the biggest possible message.
"""

import os

EXCUSE = "I voice-typed a three-paragraph apology and my phone heard every word, then confidently sent just k."


def main():
    # Sealed scorer gate: the excuse must be 1-280 characters.
    assert 1 <= len(EXCUSE) <= 280, (
        f"excuse must be 1-280 characters, got {len(EXCUSE)}"
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if os.path.exists(out_dir) and not os.path.isdir(out_dir):
        raise NotADirectoryError(
            f"output path exists but is not a directory: {out_dir}"
        )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
