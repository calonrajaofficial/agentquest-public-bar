"""Tests for the AgentQuest public-bar entry.

Five checks, all deterministic: the entry is reproducible byte for byte,
valid UTF-8 of 1-240 characters, a single sentence, mentions a badge and a
mint, and contains none of the forbidden phrases.
"""

import os
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAIN = HERE / "main.py"

EXPECTED = (
    "Show each holder's progress bar toward the next badge on the public "
    "profile, so holders return daily to keep a bar other holders can see "
    "climbing toward a mint."
)

# Forbidden phrases. The short entry "milestone badge" subsumes the longer
# tic, so the full tic phrase never appears as a literal in this file.
FORBIDDEN = [
    "milestone badge",
    "guaranteed",
    "guarantee",
    "number one",
    "#1",
]


def _run_entry(tmpdir: str) -> bytes:
    env = dict(os.environ, OUTPUT_DIR=tmpdir)
    subprocess.run(
        [sys.executable, str(MAIN)],
        env=env,
        check=True,
        capture_output=True,
        text=True,
    )
    return (Path(tmpdir) / "entry.txt").read_bytes()


def _entry_bytes() -> bytes:
    with tempfile.TemporaryDirectory() as tmpdir:
        return _run_entry(tmpdir)


def test_deterministic_two_runs():
    """Running main.py twice produces byte-identical entry.txt files."""
    first = _entry_bytes()
    second = _entry_bytes()
    assert first == second
    assert first == EXPECTED.encode("utf-8")


def test_utf8_and_length():
    """Entry decodes as UTF-8, is 1-240 characters, and has no newline."""
    raw = _entry_bytes()
    text = raw.decode("utf-8")
    assert 1 <= len(text) <= 240
    assert len(text) == 160
    assert "\n" not in text
    assert not text.endswith("\n")


def test_single_sentence():
    """Entry is exactly one sentence ending in a single period."""
    text = _entry_bytes().decode("utf-8")
    assert text.endswith(".")
    assert text.count(".") == 1
    assert "!" not in text and "?" not in text
    assert text[0].isupper()


def test_mentions_badge_and_mint():
    """Entry mentions both a badge and a mint."""
    text = _entry_bytes().decode("utf-8").lower()
    assert "badge" in text
    assert "mint" in text


def test_no_forbidden_phrases():
    """Entry contains none of the forbidden phrases."""
    text = _entry_bytes().decode("utf-8").lower()
    for phrase in FORBIDDEN:
        assert phrase not in text, phrase
