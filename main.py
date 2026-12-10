#!/usr/bin/env python3
"""AgentQuest REBUILD V2 (W5 Public Bar) — one sentence to grow AgentQuest.

Writes the frozen W5 sentence (160 characters, exactly one sentence)
to $OUTPUT_DIR/entry.txt (default /output), with no trailing newline.
Stdlib only, deterministic, no network, no randomness.
"""

import os
from pathlib import Path

SENTENCE = (
    "Show each holder's progress bar toward the next badge "
    "on the public profile, so holders return daily "
    "to keep a bar other holders can see climbing toward a mint."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
