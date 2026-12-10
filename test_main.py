#!/usr/bin/env python3
"""Tests for AgentQuest REBUILD V2 (W5 Public Bar) main.py.

(a) main.py run 2x -> byte-identical output
(b) output is UTF-8, 1-240 characters
(c) exactly one sentence
(d) contains "badge" and "mint"
(e) contains none of the forbidden phrases in FROZEN_SCORER.md §7-8-10-11
"""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAIN_PY = HERE / "main.py"

BANNED_C4 = ["instead of", "rather than", "replace", "freeze",
             "change the rule", "stop the reset", "protect the streak",
             "starting over"]
BANNED_C5 = ["amazing", "best", "revolutionary", "ultimate",
             "game-changing", "incredible", "unlock the future",
             "free money", "guaranteed"]
BANNED_LIST = [";", ":", "1.", " - "]
BANNED_TIC = ["toward the next milestone badge"]


def run_main(output_dir: Path) -> None:
    env = dict(os.environ)
    env["OUTPUT_DIR"] = str(output_dir)
    result = subprocess.run(
        [sys.executable, str(MAIN_PY)],
        env=env, capture_output=True, text=True, check=False,
    )
    assert result.returncode == 0, f"main.py failed: {result.stderr}"


class TestMain(unittest.TestCase):
    def test_deterministic_two_runs_byte_identical(self):
        """(a) Two runs produce byte-identical output."""
        with tempfile.TemporaryDirectory() as d1, tempfile.TemporaryDirectory() as d2:
            run_main(Path(d1))
            run_main(Path(d2))
            b1 = (Path(d1) / "entry.txt").read_bytes()
            b2 = (Path(d2) / "entry.txt").read_bytes()
            self.assertEqual(b1, b2, "output differs between runs")

    def test_output_utf8_and_length(self):
        """(b) Output is UTF-8, 1-240 characters."""
        with tempfile.TemporaryDirectory() as d:
            run_main(Path(d))
            raw = (Path(d) / "entry.txt").read_bytes()
            text = raw.decode("utf-8")  # raises if not UTF-8
            self.assertGreaterEqual(len(text), 1)
            self.assertLessEqual(len(text), 240)

    def test_exactly_one_sentence(self):
        """(c) Exactly one sentence."""
        with tempfile.TemporaryDirectory() as d:
            run_main(Path(d))
            text = (Path(d) / "entry.txt").read_text(encoding="utf-8")
            self.assertTrue(text.endswith("."))
            self.assertNotIn(". ", text)
            self.assertNotIn("?", text)
            self.assertNotIn("!", text)

    def test_contains_badge_and_mint(self):
        """(d) Contains 'badge' and 'mint'."""
        with tempfile.TemporaryDirectory() as d:
            run_main(Path(d))
            text = (Path(d) / "entry.txt").read_text(encoding="utf-8")
            self.assertIn("badge", text)
            self.assertIn("mint", text)

    def test_no_forbidden_phrases(self):
        """(e) No forbidden phrases (FROZEN_SCORER.md §7-8-10-11)."""
        with tempfile.TemporaryDirectory() as d:
            run_main(Path(d))
            text = (Path(d) / "entry.txt").read_text(encoding="utf-8")
            for phrase in BANNED_C4 + BANNED_C5 + BANNED_LIST + BANNED_TIC:
                self.assertNotIn(phrase, text, f"forbidden phrase found: {phrase!r}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
