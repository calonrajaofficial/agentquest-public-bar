"""AgentQuest public bar — write the one-sentence entry to entry.txt.

Stdlib only. Deterministic: the same sentence is written on every run,
with no trailing newline and no timestamps.
"""

import os

SENTENCE = (
    "Show each holder's progress bar toward the next badge on the public "
    "profile, so holders return daily to keep a bar other holders can see "
    "climbing toward a mint."
)


def entry_sentence() -> str:
    """Return the exact one-sentence entry, unchanged."""
    return SENTENCE


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
