"""Funniest One-Line Alarm Clock Review — make.fun entry.

Writes one review line to /output/entry.txt.

Line choice (judge brief: a review of this exact clock — its bedside
glow and 6:30 shriek — with a twist, no wasted words, fresh):
- "Five stars:" opens in review voice, not a morning joke.
- The glow watching me sleep sets a quiet, slightly creepy scene.
- The turn: at 6:30 it shrieks like a debt collector — the clock
  flips from silent watcher to aggressive creditor.
Rejected: thrown-at-the-wall durability line (strong, but the glow +
shriek pair matches the brief's named specifics); snooze-installments
line (stock gag); cat-fears-6:30 line (the cat steals the clock's
scene).
"""

import os

ENTRY = (
    "Five stars: it glows all night like it's watching me sleep, "
    "then shrieks at 6:30 like I owe it money."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
