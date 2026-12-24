"""Right-to-left locales must ship with dir="rtl" on <html>, the others without.

Persian was first built left-to-right: punctuation and counts landed on the
wrong side of every line.
"""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
EXPECTED = {"ar": True, "fa": True, "en": False, "ru": False, "zh": False}


@pytest.mark.parametrize("lang", sorted(EXPECTED))
def test_built_page_direction(lang):
    html = (ROOT / "site" / lang / "index.html").read_text(encoding="utf-8")
    tag = re.search(r"<html[^>]*>", html).group(0)
    assert ('dir="rtl"' in tag) is EXPECTED[lang], tag
