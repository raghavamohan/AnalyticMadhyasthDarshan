#!/usr/bin/env python3
"""Tests for quotes from works we only link to: kept checkable, and noticed when they change."""
from __future__ import annotations

import contextlib
import datetime
import hashlib
import io
import json
import tempfile
from pathlib import Path
from unittest.mock import patch

import _check_linked_sources as linked
import _quote_verify as quotes
from _check_linked_sources import CHANGED, DUE, GONE, OK, UNSURE, Page
from _reference_artifacts import _link_only_errors, load_manifest
from _reference_store import LINK_ONLY, ReferenceStore

WORK = b"<p>There is something it is like to be that organism.</p>"
TODAY = datetime.date(2026, 12, 30)
URL = "https://example.test/work"


def _row(**changes) -> dict:
    row = {
        "repo_path": "References/Science/Work-1974.html",
        "kind": "linked-reference",
        "state": "linked",
        "tags": ["Work 1974"],
        "source": {"bytes": len(WORK), "sha256": hashlib.sha256(WORK).hexdigest(),
                   "media_type": "text/html", "urls": [URL]},
        "target": {"storage": LINK_ONLY, "r2_key": None, "public_url": "https://doi.org/10.1/work"},
        "linked": {"checked_on": "2026-12-01"},
    }
    return {**row, **changes}


def _quote(phrase: str = "something it is like to be") -> quotes.ExtractedQuote:
    return quotes.ExtractedQuote("Study", phrase, "> — Work 1974, p. 1", ("Work 1974",))


def _state(page: Page, row: dict | None = None) -> linked.Result:
    return linked.check_recorded_work(row or _row(), [_quote()], TODAY, lambda _url: page)


def test_recorded_work_is_fine_only_when_the_copy_is_identical() -> None:
    assert _state(Page(200, WORK)).state == OK
    changed = _state(Page(200, WORK + b"<p>New edition</p>"))
    assert changed.state == CHANGED and "cited p. 1: found (p1)" in changed.detail
    assert "NOT FOUND" in _state(Page(200, b"<p>Quite different words now</p>")).detail


def test_missing_and_refusing_sites_are_not_called_fine() -> None:
    assert _state(Page(404)).state == GONE
    assert _state(Page(-1)).state == GONE
    refused = _state(Page(403, note="HTTP 403"))
    assert refused.state == UNSURE and "HTTP 403" in refused.detail
    old = _row(linked={"checked_on": "2025-06-01"})
    assert _state(Page(403, note="HTTP 403"), old).state == DUE
    # A sign-in page in place of the document is a refusal, not a new edition.
    pdf = _row()
    pdf["source"] = {**pdf["source"], "media_type": "application/pdf"}
    assert _state(Page(200, b"<html>Please sign in</html>"), pdf).state == UNSURE


def test_second_address_counts_when_the_first_fails() -> None:
    row = _row()
    row["source"] = {**row["source"], "urls": [URL, URL + "/2"]}
    get = lambda url: Page(200, WORK) if url.endswith("/2") else Page(404)
    assert linked.check_recorded_work(row, [], TODAY, get).state == OK


def test_quoted_web_page_may_change_but_must_keep_our_words() -> None:
    check = lambda page: linked.check_quoted_page(URL, "Work", [_quote()], lambda _url: page).state
    assert check(Page(200, WORK + b"<p>An added paragraph</p>")) == OK
    assert check(Page(200, b"<p>Rewritten</p>")) == CHANGED
    assert check(Page(410)) == GONE
    assert check(Page(503)) == UNSURE


def test_dois_are_looked_up_in_the_register() -> None:
    seen = []

    def get(url: str) -> Page:
        seen.append(url)
        return Page(404, note="HTTP 404")

    assert linked.check_link("https://doi.org/10.1038/nrn2787", "Study", get).state == GONE
    assert seen == ["https://doi.org/api/handles/10.1038/nrn2787"]


def test_outside_links_are_read_whole_and_our_own_left_out() -> None:
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "Study.md"
        path.write_text("[a](https://x.test/S0140-6736(05)1.pdf) <https://y.test/b> https://z.test/c.\n"
                        "[own](https://analyticmadhyasthdarshan.org/Studies/A.pdf) [d](https://x.test/d#part)\n",
                        encoding="utf-8")
        assert linked.outside_links([path]) == {
            url: ["Study"] for url in ("https://x.test/S0140-6736(05)1.pdf", "https://x.test/d",
                                       "https://y.test/b", "https://z.test/c")}


def test_accept_records_the_new_copy_and_its_date() -> None:
    new = WORK + b"<p>Second edition</p>"
    with tempfile.TemporaryDirectory() as folder, contextlib.redirect_stdout(io.StringIO()):
        path = Path(folder) / "manifest.json"
        path.write_text(json.dumps({"artifacts": [_row()]}), encoding="utf-8")
        accept = lambda page, by_hand=False: linked.accept(
            "Work 1974", by_hand=by_hand, today=TODAY, get=lambda _url: page, path=path)
        assert accept(Page(403, note="HTTP 403")) == 2
        assert json.loads(path.read_text(encoding="utf-8"))["artifacts"][0] == _row()
        assert accept(Page(403), by_hand=True) == 0
        row = json.loads(path.read_text(encoding="utf-8"))["artifacts"][0]
        assert row["linked"]["checked_on"] == "2026-12-30" and row["source"] == _row()["source"]
        assert accept(Page(200, new)) == 0
        row = json.loads(path.read_text(encoding="utf-8"))["artifacts"][0]
        assert row["source"]["sha256"] == hashlib.sha256(new).hexdigest()


def test_quote_from_a_linked_work_is_checked_against_the_exact_copy() -> None:
    """The store fetches the recorded copy into the cache, and refuses any other."""
    class Reply(io.BytesIO):
        pass

    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        manifest = root / "manifest.json"
        manifest.write_text(json.dumps({"artifacts": [_row()]}), encoding="utf-8")
        store = ReferenceStore(manifest_path=manifest, references_root=root / "References", cache_root=root / "cache")
        with patch("urllib.request.urlopen", side_effect=lambda *_a, **_k: Reply(WORK + b"x")):
            try:
                store.resolve("Work 1974", allow_download=True)
            except ValueError:
                pass
            else:
                raise AssertionError("a changed copy was accepted")
        with patch("urllib.request.urlopen", side_effect=lambda *_a, **_k: Reply(WORK)):
            path = store.resolve("Work 1974", allow_download=True)
        assert path.read_bytes() == WORK and (root / "cache") in path.parents


def test_a_source_that_does_not_open_fails_the_quote_check() -> None:
    def missing(_tag: str) -> Path:
        raise FileNotFoundError("the copy has changed")

    output = io.StringIO()
    with (patch.object(quotes, "parse_reference_registry", return_value={"Work 1974": Path("Work.pdf")}),
          patch.object(quotes, "collect_quotes", return_value=[_quote()]),
          patch.object(quotes, "resolve_reference_path", side_effect=missing),
          contextlib.redirect_stdout(output)):
        assert quotes.run_verify() == 1
    assert "not_checked=1" in output.getvalue() and "the copy has changed" in output.getvalue()


def test_quotes_are_matched_to_the_source_named_below_them() -> None:
    text = ('> **"First."**\n> **"Second."**\n> - MVD, p. 196\n\n'
            '> **"Third."**\n> — SEP Concept of the Aesthetic\n\n'
            '> **"Fourth."**\n> - Curry, Mullins, and Whitehouse 2019\n\n'
            '> **"Fifth."**\n\nPlain text.\n\n'
            '- **Curry, Mullins, and Whitehouse 2019** - Curry. ["Title"](https://ora.test/8).\n')
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "Study.md"
        path.write_text(text, encoding="utf-8")
        found = quotes.extract_quotes_from_markdown(path, ["SEP Concept of the Aesthetic", "SEP"])
    assert [(q.phrase, q.tags, q.link) for q in found] == [
        ("First.", ("MVD",), None), ("Second.", ("MVD",), None),
        ("Third.", ("SEP Concept of the Aesthetic",), None),
        ("Fourth.", (), "https://ora.test/8"), ("Fifth.", (), None)]


def test_link_only_rows_are_complete_and_never_stored() -> None:
    absent = Path("no-such-file.pdf")
    assert _link_only_errors(_row(), absent) == []
    assert _link_only_errors(_row(linked={}), absent)
    assert _link_only_errors(_row(), Path(__file__))
    own = _row(target={"storage": LINK_ONLY, "public_url": "https://analyticmadhyasthdarshan.org/References/a.pdf"})
    assert _link_only_errors(own, absent)
    assert _link_only_errors(_row(target={**_row()["target"], "r2_key": "References/a.pdf"}), absent)


def test_every_quoted_work_on_record_can_be_checked() -> None:
    """No study may quote a link-only work whose copy we have not recorded."""
    rows = [row for row in load_manifest()["artifacts"] if row["target"]["storage"] == LINK_ONLY]
    assert rows
    assert all(row["tags"] and row["source"]["urls"] for row in rows)


def main() -> int:
    tests = [value for name, value in sorted(globals().items()) if name.startswith("test_")]
    failed = 0
    for test in tests:
        try:
            test()
            print(f"PASS {test.__name__}")
        except Exception as exc:  # pragma: no cover - CLI diagnostics
            failed += 1
            print(f"FAIL {test.__name__}: {type(exc).__name__}: {exc}")
    print(f"\n{len(tests) - failed}/{len(tests)} tests passed.")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
