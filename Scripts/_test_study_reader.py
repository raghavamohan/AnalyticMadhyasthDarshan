"""Enforce reader data contracts and synchronized, screen-only generated assets."""
from __future__ import annotations

import re
import subprocess
import tempfile
import unittest
from urllib.parse import parse_qs, urlparse
from pathlib import Path
from unittest.mock import patch

from bs4 import BeautifulSoup

from _common import BASE
from _convert_to_pdf import convert_to_html, _study_toolbar_html
import _study_reader
from _study_passages import reading_minutes
from _study_reader import (CONDENSED_FROM_RE, companion_notes, companion_notes_html, reader_assets,
                           refresh_companion_notes, short_version)


class StudyReaderTests(unittest.TestCase):
    def test_feedback_prefills_and_companion_returns_to_parent_study(self):
        source = BASE / 'Studies/Nature-Of-Time/Research-Note-Time.md'
        title = 'Time: "duration" & change / काल'
        soup = BeautifulSoup(_study_toolbar_html(source,title=title),'html.parser')
        self.assertEqual(soup.select_one('.study-toolbar-back')['href'],'../index.html#study-Nature-Of-Time')
        fields = parse_qs(urlparse(soup.select_one('.study-toolbar-feedback')['href']).query)
        self.assertEqual(fields['study'],[title])
        self.assertEqual(fields['title'],['Study feedback: '+title])
        self.assertEqual(fields['template'],['study-feedback.yml'])
        self.assertEqual(len(soup.select('.study-toolbar-feedback')),1)
        form = (BASE / '.github/ISSUE_TEMPLATE/study-feedback.yml').read_text(encoding='utf-8')
        # The link's custom query keys must name text fields in the generated
        # GitHub form. This contract check needs no separate YAML dependency.
        inputs = {identifier: kind for kind, identifier in re.findall(r'^  - type: (input|textarea)\n    id: (\w+)\n',form,re.M)}
        self.assertEqual(inputs['study'],'input')
        self.assertEqual(inputs['location'],'input')
        self.assertEqual(inputs['description'],'textarea')
        self.assertIn('required: true',form.split('    id: description\n',1)[1])

    def test_study_lists_the_published_notes_beside_it(self):
        # A real slug: only studies in the catalog have published notes.
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            folder = root / "Studies" / "Nature-Of-Time"
            folder.mkdir(parents=True)

            def write(stem, heading, opening="", page=True):
                (folder / f"{stem}.md").write_text(f"# {heading}\n\n{opening}\n\n## 1. Start\n", encoding="utf-8")
                if page:
                    (folder / f"{stem}.html").write_text(
                        f'<main id="main"><h1>{heading}</h1><p data-reader-passage id="a">Text.</p></main>', encoding="utf-8")

            write("Nature-Of-Time", "Nature of Time")
            write("Presenters-Companion-Time", "PRESENTER'S COMPANION")
            write("Research-Note-A-Pass-Two", "Research Note: Second")
            write("Research-Note-B-Pass-One", "Research Note: First")
            write("Research-Note-C", "Research Note: Unlinked")
            write("Technical-Note-D", "Technical Note: Linked &lt;b&gt;", "For [the study](Nature-Of-Time.md).")
            write("Time-Map", "A Map")
            write("Research-Note-E", "No page yet", page=False)
            write("Research-Template-F", "Template")
            source = folder / "Nature-Of-Time.md"

            notes = companion_notes(source, root=root)
            self.assertEqual([(note["title"], note["kind"]) for note in notes], [
                ("Linked <b>", "Technical note"), ("Unlinked", "Research note"), ("A Map", "Study aid"),
                ("First", "Research note"), ("Second", "Research note"), ("Time", "Presenter’s companion")])
            listed = companion_notes_html(source, root=root)
            self.assertIn("Linked &lt;b&gt;</a><span>Technical note · ~1 min read", listed)
            self.assertEqual(companion_notes_html(folder / "Research-Note-C.md", root=root), "")

            script = '<script defer src="../../Assets/reader/search.js?v=1"></script>'
            page = refresh_companion_notes(f"<main></main>{script}", source, root=root)
            self.assertEqual(page, f"<main></main>{listed}{script}")
            self.assertEqual(refresh_companion_notes(page, source, root=root), page)
            for path in folder.glob("*-*.md"):
                if path != source:
                    path.unlink()
            self.assertEqual(refresh_companion_notes(page, source, root=root), f"<main></main>{script}")

    def test_reader_data_and_recovery(self):
        result = subprocess.run(["node", str(BASE / "Scripts/_test_study_reader.mjs")], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_generated_controls_preserve_content_and_print_boundary(self):
        with tempfile.TemporaryDirectory(dir=BASE) as directory:
            source = Path(directory) / "reader.md"
            source.write_bytes(b"# Reader\n\nFirst passage.\n\n## Argument\n\nSecond passage.\n\n### Detail\n\nThird passage.\n")
            html = convert_to_html(source, include_web_chrome=True).read_text(encoding="utf-8")
            soup = BeautifulSoup(html, "html.parser")
            identifiers = [node["id"] for node in soup.select("[id]")]
            self.assertEqual(len(identifiers), len(set(identifiers)))
            self.assertIsNone(soup.select_one("main .reader-chrome"))
            self.assertEqual(soup.select_one("main h2").text, "Argument")
            self.assertIn('.reader-chrome { display: none !important; }', html)
            self.assertEqual(soup.select_one('link[href*="reader.css"]')["media"], "screen")
            self.assertIn("defer", soup.select_one('script[src*="reader.js"]').attrs)
            self.assertTrue(soup.select_one("#reader-resume").has_attr("hidden"))
            self.assertFalse(soup.select_one("#reader-tools").has_attr("open"))
            for node in soup.select("[aria-controls]"):
                self.assertIsNotNone(soup.find(id=node["aria-controls"]))
            plain = convert_to_html(source, include_web_chrome=False).read_text(encoding="utf-8")
            self.assertNotIn('id="reader-tools"', plain)
            self.assertNotIn('src="../Assets/reader/', plain)

    def test_every_tracked_reader_uses_current_assets(self):
        result = subprocess.run(["git", "ls-files", "-z", "Studies/**/*.html", "Applications/**/*.html"], cwd=BASE, capture_output=True, check=True)
        checked = 0
        for name in result.stdout.decode("utf-8").split("\0"):
            if not name:
                continue
            path = BASE / name
            if not path.with_suffix(".md").is_file():
                continue
            html = path.read_text(encoding="utf-8")
            if 'class="study-toolbar"' not in html:
                continue
            with self.subTest(reader=name):
                for asset in reader_assets(path.with_suffix(".md")):
                    self.assertTrue(asset in html, "Regenerate this reader with _convert_to_pdf.py")
                self.assertIn('id="reader-tools"', html)
                self.assertEqual(len(re.findall(r'id="reader-tools"', html)), 1)
            checked += 1
        self.assertGreater(checked, 30, "Reader discovery missed the published corpus")


class ShortVersionTests(unittest.TestCase):
    def test_short_version_is_listed_first_and_marked(self):
        source = BASE / "Studies/Why-Humans-Are-Not-Just-Material/Why-Humans-Are-Not-Just-Material.md"
        short = short_version(source)
        first = companion_notes(source)[0]
        self.assertEqual((first["href"], first["kind"]), (f"{short.stem}.html", "Five-minute version"))
        self.assertIn(f'<li data-short-version><a href="{short.stem}.html">', companion_notes_html(source))
        self.assertIsNone(short_version(BASE / "Studies/Nature-Of-Time/Nature-Of-Time.md"))

    def test_short_versions_take_five_minutes_and_name_their_edition(self):
        found = sorted(BASE.glob("Studies/*/Five-Minute-Version-*.md"))
        self.assertTrue(found)
        for path in found:
            with self.subTest(path.name):
                self.assertEqual(path.stem, f"Five-Minute-Version-{path.parent.name}")
                self.assertLessEqual(reading_minutes(path.with_suffix(".html").read_text(encoding="utf-8")), 5)
                self.assertRegex(path.read_text(encoding="utf-8"), CONDENSED_FROM_RE)

    def test_reminder_when_the_study_has_a_later_edition(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp) / "Studies/A"
            folder.mkdir(parents=True)
            (folder / "A.md").write_text("# A\n\n**Edited on:** May 2, 2026, 7:00 AM IST\n", encoding="utf-8")
            short = folder / "Five-Minute-Version-A.md"
            short.with_suffix(".html").write_text("<main></main>", encoding="utf-8")
            with patch.object(_study_reader, "BASE", Path(temp)), \
                    patch.object(_study_reader, "public_markdown", return_value=True), \
                    patch("_publication_inventory.public_studies", return_value={("Studies", "A")}):
                for edition, count in (("May 2, 2026", 0), ("April 1, 2026", 1)):
                    short.write_text(f"# A\n\ncondensed from the edition of {edition}.\n", encoding="utf-8")
                    self.assertEqual(len(_study_reader.outdated_short_versions()), count, edition)


if __name__ == "__main__":
    unittest.main()
