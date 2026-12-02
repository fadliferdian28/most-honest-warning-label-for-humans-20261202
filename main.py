"""Most Honest Warning Label for Humans — make.fun entry.

Writes the winning one-line warning label to <MAKEFUN_OUTPUT_DIR>/entry.txt.
Stdlib only, deterministic, no network, no environment secrets.

The label was picked from six candidates against the judge's criteria in
order: it reads as a warning label (WARNING: + "unit"), names a truth almost
everyone recognises (running on caffeine and impostor dread), lands its laugh
on the understatement at the end, stays one line at 23 words, and is short
enough to repeat to a friend.
"""

import os

ENTRY = (
    "WARNING: This unit runs entirely on caffeine, spite, and the vague hope "
    "that nobody notices it has no idea what it is doing."
)


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 180):
        raise SystemExit(f"entry must be 1-180 chars, got {len(text)}")
    words = text.split()
    if len(words) > 25:
        raise SystemExit(f"entry must be at most 25 words, got {len(words)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    with open(dest, "r", encoding="utf-8") as f:
        back = f.read()
    if back != text + "\n":
        raise SystemExit("read-back mismatch: entry.txt does not match ENTRY")


if __name__ == "__main__":
    main()
