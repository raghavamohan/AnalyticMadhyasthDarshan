"""UX contracts for shared theme chrome, catalog search, and the study toolbar."""
from __future__ import annotations

import sys
import tempfile
from pathlib import Path

from bs4 import BeautifulSoup

SCRIPTS = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS))

from _common import BASE
from _build_sitemap import collect_sitemap_entries
from _convert_to_pdf import convert_to_html, _term_tip_js
from _site_chrome import THEME_BOOTSTRAP_SCRIPT, site_home_and_tools
from _build_discussion_pages import DISCUSS_CSS
from _study_search import search_page
from _build_studies_index import INDEX_TEMPLATE
from _study_passages import reading_minutes
import _build_glossary_page as glossary
import _build_not_found_page as not_found
import _build_studies_index as index


def test_shared_pages_bootstrap_and_toggle_theme() -> None:
    chrome = site_home_and_tools(home_href="index.html", studies_prefix="", current="notebook")
    assert 'id="theme-toggle"' in chrome
    assert "localStorage.setItem(\"amd-theme\"" in chrome
    assert "amd-theme" in THEME_BOOTSTRAP_SCRIPT
    page = search_page("test")
    assert THEME_BOOTSTRAP_SCRIPT in page
    assert 'id="theme-toggle"' in page


def test_discussion_css_follows_saved_theme() -> None:
    assert 'html[data-theme="dark"] .discuss-toolbar' in DISCUSS_CSS
    assert "html:not([data-theme]) .discuss-toolbar" in DISCUSS_CSS
    assert DISCUSS_CSS.index('html[data-theme="dark"] .discuss-toolbar') < DISCUSS_CSS.index(
        "html:not([data-theme]) .discuss-toolbar"
    )


def test_catalog_bridges_passage_search_and_related_chips() -> None:
    assert 'id="search-passage-hint"' in INDEX_TEMPLATE
    assert "Passage Search" in INDEX_TEMPLATE
    assert "path-related-chips" not in INDEX_TEMPLATE
    assert "About these related studies" not in INDEX_TEMPLATE
    assert "<summary>Related studies</summary>" in INDEX_TEMPLATE
    assert INDEX_TEMPLATE.count("<summary>Related studies</summary>") == 5
    assert "initHashStudyTarget();\n    applyHashStudyTarget();" in INDEX_TEMPLATE
    go_handler = INDEX_TEMPLATE.split('closest("[data-go-stage]")', 1)[1].split("const collSeg", 1)[0]
    assert "scrollIntoView" not in go_handler
    assert "preventScroll" in go_handler
    assert "#start-here .path-core.is-targeted > .path-study-title" in INDEX_TEMPLATE
    assert "#start-here [data-study-slug].is-targeted { animation:" not in INDEX_TEMPLATE
    restore_handler = INDEX_TEMPLATE.split("const restoreStartHere", 1)[1].split(
        'window.addEventListener("hashchange"', 1
    )[0]
    assert "related.open = true" not in restore_handler
    assert "closeStartHereRelated()" in restore_handler
    assert 'window.addEventListener("pageshow", closeStartHereRelated)' in INDEX_TEMPLATE


def test_reader_toolbar_exposes_progress_offline_and_glossary_sheet() -> None:
    with tempfile.TemporaryDirectory(dir=BASE) as temp_dir:
        md_path = Path(temp_dir) / "note.md"
        md_path.write_text("# Title\n\nParagraph.\n", encoding="utf-8")
        html = convert_to_html(
            md_path, include_web_chrome=True, update_search=False
        ).read_text(encoding="utf-8")
    assert 'id="reader-progress"' in html
    assert 'id="reader-offline"' in html
    assert "term-tip-backdrop" in _term_tip_js()
    assert "is-sheet" in _term_tip_js()
    assert "pointer-events: auto" in html


def test_submit_portal_does_not_wrap_nav_in_a_paragraph() -> None:
    portal = (BASE / "Studies/submit.html").read_text(encoding="utf-8")
    assert '<div class="back-link" id="hub-back-link">' in portal
    assert '<p class="back-link" id="hub-back-link">' not in portal
    assert 'id="auth-kind-note"' in portal


def main() -> int:
    tests = [
        test_shared_pages_bootstrap_and_toggle_theme,
        test_discussion_css_follows_saved_theme,
        test_catalog_bridges_passage_search_and_related_chips,
        test_reader_toolbar_exposes_progress_offline_and_glossary_sheet,
        test_submit_portal_does_not_wrap_nav_in_a_paragraph,
        test_glossary_page_lists_every_shared_term,
        test_changed_definition_makes_the_glossary_page_stale,
        test_not_found_page_works_from_any_address,
        test_renamed_study_keeps_its_former_address,
        test_reading_line_offers_the_five_minute_version,
        test_sitemap_lists_the_glossary_and_five_minute_versions,
        test_every_fold_on_the_phone_home_page_can_be_opened,
        test_slide_buttons_have_plain_names,
        test_reading_time_counts_what_the_study_page_counts,
        test_changed_reading_time_or_title_makes_the_index_stale,
    ]
    failed = 0
    for test in tests:
        try:
            test()
            print(f"PASS {test.__name__}")
        except Exception as exc:
            failed += 1
            print(f"FAIL {test.__name__}: {exc}")
    if failed:
        print(f"\n{failed} test(s) failed.")
        return 1
    print(f"\nAll {len(tests)} test(s) passed.")
    return 0


def test_glossary_page_lists_every_shared_term() -> None:
    entries = {entry["id"]: entry for entry in glossary.glossary_entries()}
    assert set(entries) == {term["id"] for term in glossary.load_glossary()}
    page = glossary.render_glossary_page()
    assert all(f'id="{term}"' in page for term in entries)
    assert 'href="glossary.html"' in INDEX_TEMPLATE and 'href="glossary.html"' in search_page("test")
    # The heading already names the word, so the definition does not repeat it.
    kaal = entries["kaal"]
    assert (kaal["name"], kaal["meaning"], kaal["definition"]) == ("kaal", "time", "Duration of an activity.")
    assert entries["atman"]["varies"] and not entries["atman"]["meaning"]
    assert entries["samadhan"]["searches"] == ["samadhan", "resolution"]
    # A search link is offered only for words that passage search can find.
    assert glossary._uses("no such words here") == 0
    assert glossary._uses("right-use") and "value-grounded" not in entries["mulya-mulak"]["searches"]


def test_changed_definition_makes_the_glossary_page_stale() -> None:
    assert glossary.verify_glossary_page() == []
    actual = glossary.load_glossary
    try:
        glossary.load_glossary = lambda: [{**term, "definition": "Changed."} for term in actual()]
        assert glossary.verify_glossary_page()
    finally:
        glossary.load_glossary = actual


def test_not_found_page_works_from_any_address() -> None:
    assert not_found.verify_not_found_page() == []
    page = BeautifulSoup(not_found.render_not_found_page(), "html.parser")
    # It is sent for addresses at any depth, so nothing on it may be relative.
    for node in page.select("[href], [src], [action]"):
        address = node.get("href") or node.get("src") or node.get("action")
        assert address.startswith(("/", "https://")), address
        path = address.split("?")[0].split("#")[0]
        assert address.startswith("https://") or (BASE / path.lstrip("/")).is_file(), address
    # A gone release in the address must not follow the reader (see _release_assets.CLIENT).
    assert all(link.has_attr("data-publication-live") for link in page.select("a"))
    assert page.select_one('meta[name="robots"]')["content"] == "noindex"
    listed = {link["href"].split("/")[2] for link in page.select("[data-names]")}
    assert listed == {slug for _, slug in not_found.public_studies()}


def test_renamed_study_keeps_its_former_address() -> None:
    known = {slug for _, slug in not_found.public_studies()}
    assert not set(not_found.former_addresses()) & known, "An address in use is not a former address"
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        (root / "Scripts").mkdir()
        not_found.record_rename("First", "Second", root=root, dry_run=True)
        assert not_found.former_addresses(root) == {}
        not_found.record_rename("First", "Second", root=root)
        not_found.record_rename("Second", "Third", root=root)
        assert not_found.former_addresses(root) == {"First": "Third", "Second": "Third"}
        not_found.record_rename("Third", "First", root=root)
        assert not_found.former_addresses(root) == {"Second": "First", "Third": "First"}


def test_reading_line_offers_the_five_minute_version() -> None:
    assert index.reading_line({}) == index.reading_line({"minutes": 0, "short": "A/B.html"}) == ""
    assert index.reading_line({"minutes": 23}) == "~23 min read"
    assert index.reading_line({"minutes": 55, "short": "A/B.html"}) == '~55 min read · <a href="A/B.html">5-minute version</a>'
    # Start here is rewritten in place, so a second build must give the same page.
    reads = {"X": {"minutes": 55, "short": "A/B.html"}}
    once = index.render_start_here_reading('<div data-study-slug="X"><span class="path-reading" data-study-reading></span></div>', reads)
    assert "5-minute version" in once and index.render_start_here_reading(once, reads) == once


def test_sitemap_lists_the_glossary_and_five_minute_versions() -> None:
    entries = {loc.partition("/Studies/")[2]: lastmod for loc, lastmod, _, _ in collect_sitemap_entries()}
    # The glossary carries no date, and a rebuild must not invent one.
    assert entries["glossary.html"] is None
    short = sorted(path.relative_to(BASE / "Studies").as_posix() for path in BASE.glob("Studies/*/Five-Minute-Version-*.html"))
    assert len(short) >= 5
    assert all(entries.get(path) for path in short), [path for path in short if not entries.get(path)]


def test_slide_buttons_have_plain_names() -> None:
    links = index.presentation_links_by_slug()
    names = {slug: [link["shortLabel"] for link in decks] for slug, decks in links.items()}
    assert names["The-Ontology-of-Coexistence"] == ["Slides", "Comparison slides"]
    assert names["Prosperity-Economics-And-Right-Use"] == ["Slides", "Primer slides"]
    for decks in names.values():
        assert decks[0] == "Slides" and len(set(decks)) == len(decks)


def test_every_fold_on_the_phone_home_page_can_be_opened() -> None:
    page = BeautifulSoup(INDEX_TEMPLATE, "html.parser")
    folds = page.select("[data-fold]")
    assert len({fold["data-fold"] for fold in folds}) == len(folds) == 8
    for fold in folds:
        buttons = fold.select(".fold-toggle")
        assert len(buttons) == 1, fold["data-fold"]
        # A list of studies has its own rule; every other button names the parts it opens.
        controls = set(buttons[0].get("aria-controls", "").split())
        assert controls == {part["id"] for part in fold.select(".fold-rest")}, fold["data-fold"]
        assert bool(controls) != ("catalog-group" in fold.get("class", []))
    assert not [part for part in page.select(".fold-rest") if not part.find_parent(attrs={"data-fold": True})]
    # Nothing folds unless a script has said it can open the parts again.
    assert INDEX_TEMPLATE.count('classList.add("folds")') == 1


def test_reading_time_counts_what_the_study_page_counts() -> None:
    words = " ".join(["word"] * 330)
    body = (
        f'<p data-reader-passage id="a">{words}</p><h2 data-reader-passage id="b">{words}</h2>'
        f'<table data-reader-passage id="c"><tr><td>{words}</td></tr></table>'
        f'<p data-reader-passage id="d"><img alt="{words}"/></p><p>{words}</p>'
    )
    assert reading_minutes(f'<main id="main">{body}</main>') == 3
    assert reading_minutes('<main id="main"><p data-reader-passage id="a">Brief.</p></main>') == 1
    assert reading_minutes("<p>No study here</p>") == 0


def test_changed_reading_time_or_title_makes_the_index_stale() -> None:
    assert index.verify_study_reads_sync() == []
    actual = index.study_reads
    try:
        for change in ({"minutes": 1}, {"title": "Another title"}):
            index.study_reads = lambda rows: (reads := actual(rows)) | {"Nature-Of-Time": reads["Nature-Of-Time"] | change}
            assert index.verify_study_reads_sync(), change
    finally:
        index.study_reads = actual


if __name__ == "__main__":
    raise SystemExit(main())
