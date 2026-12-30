#!/usr/bin/env python3
"""Tests for checked-in script-free reference normalizations.

The private original HTML is available while developing the normalizer and is
removed from Git after its checksum-verified R2 upload.  A fresh clone therefore
validates the reviewed Markdown output; a pre-cutover checkout also re-runs the
normalizer against the original bytes.
"""
from __future__ import annotations

from pathlib import Path

from _common import BASE
from _normalize_reference_html import normalize

MCTAGGART = BASE / "References/Modern-Philosophy/McTaggart-1908-The-Unreality-of-Time.html"


def normalized_text(source: Path) -> str:
    if source.is_file():
        return normalize(source)
    return source.with_suffix(".md").read_text(encoding="utf-8")


def test_wikisource_profile_keeps_text_and_drops_site_chrome() -> None:
    text = normalized_text(MCTAGGART)
    assert text.startswith("# The Unreality of Time\n")
    assert "John McTaggart Ellis McTaggart" in text
    assert "It doubtless seems highly paradoxical" in text
    assert "sister projects" not in text
    folded = text.casefold()
    for forbidden in ("<script", "<iframe", "<form", "javascript:"):
        assert forbidden not in folded
    assert len(text) > 40_000


def main() -> int:
    tests = [
        test_wikisource_profile_keeps_text_and_drops_site_chrome,
    ]
    failed = 0
    for test in tests:
        try:
            test()
            print(f"PASS {test.__name__}")
        except Exception as exc:  # pragma: no cover - CLI diagnostics
            failed += 1
            print(f"FAIL {test.__name__}: {exc}")
    print(f"\n{len(tests) - failed}/{len(tests)} tests passed.")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
