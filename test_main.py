"""Tests for the cold brew concentrate entry."""

import os
import re
import subprocess
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import LINE, validate


def test_line_within_180_chars():
    assert 1 <= len(LINE) <= 180


def test_line_is_single_line():
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE == LINE.strip()


def test_line_has_coffee_and_water_grams():
    assert re.search(r"\d+g\b.*coffee", LINE)
    assert re.search(r"\d+g\b.*water", LINE)


def test_line_has_grind_term():
    assert "coarse-ground" in LINE


def test_line_has_steep_time():
    assert re.search(r"\d+ hours", LINE)


def test_line_has_dilution_ratio():
    assert "1:1" in LINE


def test_line_has_pro_secret():
    assert "Secret:" in LINE
    assert "salt" in LINE
    assert "bitterness" in LINE


def test_validate_accepts_line():
    validate(LINE)


def test_validate_rejects_long_line():
    with pytest.raises(ValueError):
        validate("x" * 181)


def test_validate_rejects_multiline():
    with pytest.raises(ValueError):
        validate("one\ntwo")


def test_main_writes_entry_txt(tmp_path, monkeypatch):
    monkeypatch.setenv("MAKEFUN_OUTPUT_DIR", str(tmp_path))
    result = subprocess.run(
        [sys.executable, "main.py"],
        cwd=os.path.dirname(os.path.abspath(__file__)),
        capture_output=True,
        text=True,
        env={**os.environ, "MAKEFUN_OUTPUT_DIR": str(tmp_path)},
    )
    assert result.returncode == 0
    entry = tmp_path / "entry.txt"
    assert entry.exists()
    assert entry.read_text(encoding="utf-8") == LINE
    assert result.stdout.strip() == LINE
