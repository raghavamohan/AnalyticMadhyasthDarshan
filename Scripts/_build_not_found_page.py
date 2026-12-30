#!/usr/bin/env python3
"""Build 404.html, the page a reader sees at an address that holds nothing.

The site Worker (infra/site-worker/src/index.js) sends it, with status 404, to
browsers that ask for a missing page. It lists the studies, and a small script
puts those that resemble the address first. Former study addresses come from
former-study-addresses.json, which _rename_study.py keeps up to date.
"""
from __future__ import annotations

import argparse
import json
import re
from html import escape
from pathlib import Path

from _common import BASE, configure_utf8_stdio, favicon_link_tags, write_text_lf
from _publication_inventory import public_studies
from _site_chrome import SITE_CHROME_CSS, THEME_BOOTSTRAP_SCRIPT, site_home_and_tools
from _study_catalog import StudyTable, load_catalog_rows
from _study_search import ASSETS, digest
from _theme_icons import THEME_MOTION_CSS

OUTPUT = BASE / "404.html"
FORMER = "Scripts/former-study-addresses.json"
REPORT = "https://github.com/raghavamohan/AnalyticMadhyasthDarshan/issues/new?template=study-feedback.yml"

PAGE_CSS = """
.missing-page h2 { margin:32px 0 8px; font:600 22px/1.3 Georgia,serif; }
.missing-page ul { margin:0; padding-left:20px; }
.missing-page li { margin-bottom:8px; break-inside:avoid; }
.missing-suggestions { margin:24px 0; padding:4px 20px 14px; border:1px solid var(--search-edge); border-left:4px solid var(--search-link); border-radius:6px; }
.missing-suggestions h2 { margin-top:14px; }
.missing-suggestions a { display:inline-block; padding:6px 0; font-weight:600; }
.missing-studies { columns:2 280px; }
"""

PAGE_SCRIPT = r"""
(() => {
  const path = decodeURIComponent(location.pathname);
  const words = text => text.toLowerCase().split(/[^a-z0-9]+/).filter(Boolean);
  const parts = path.split("/").map(part => words(part.replace(/\.[a-z0-9]{2,5}$/i, "")).join(" ")).filter(Boolean);
  const small = new Set("a an and are for from how in is not of on the to with html pdf studies study applications technical research note".split(" "));
  const key = text => [...new Set(words(text).filter(word => !small.has(word)))];
  // The same word, or two that begin alike: "economy" and "economics", or a slip near the end.
  const near = (one, two) => one === two || (one.length > 4 && one.slice(0, 5) === two.slice(0, 5));
  const asked = key(parts.join(" "));
  const likeness = link => {
    if (link.dataset.page) return link.dataset.page.split(" ").includes(parts.at(-1)) ? 1.5 : 0;
    return Math.max(...link.dataset.names.split(" | ").map(name => {
      if (parts.includes(words(name).join(" "))) return 2;
      const wanted = key(name);
      return 2 * wanted.filter(word => asked.some(other => near(word, other))).length / (wanted.length + asked.length || 1);
    }));
  };
  const found = [...document.querySelectorAll("[data-page], [data-names]")].map(link => ({ link, like: likeness(link) }))
    .sort((one, two) => two.like - one.like);
  const close = found.filter(item => item.like >= 0.4 && item.like > found[0].like * 0.7).slice(0, 3);
  if (!close.length) return;
  const box = document.querySelector(".missing-suggestions");
  box.querySelector("ul").append(...close.map(({ link }) => {
    const item = document.createElement("li");
    item.append(link.cloneNode(true));
    return item;
  }));
  box.hidden = false;
})();
"""


def former_addresses(root: Path = BASE) -> dict[str, str]:
    path = root / FORMER
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}


def record_rename(old: str, new: str, *, root: Path = BASE, dry_run: bool = False) -> None:
    """Remember a study's former address, and lead still older ones to the new name."""
    former = {name: new if target == old else target for name, target in former_addresses(root).items()}
    former[old] = new
    former.pop(new, None)  # The study went back to a name it had before.
    if dry_run:
        print(f"Would record the former address {old} in {FORMER}")
        return
    write_text_lf(root / FORMER, json.dumps(dict(sorted(former.items())), indent=2) + "\n")
    print(f"Recorded the former address {old} in {FORMER}")


def _study_links() -> str:
    published, former, items = public_studies(), former_addresses(), []
    for table in StudyTable:
        folder = "Applications" if table is StudyTable.APPLIED else "Studies"
        for row in load_catalog_rows(table):
            if (folder, row.slug) not in published:
                continue
            title = re.sub(r"<[^>]+>", "", row.title)
            names = dict.fromkeys([row.slug.replace("-", " "), title, *(old.replace("-", " ") for old, new in former.items() if new == row.slug)])
            items.append(f'<li><a href="/{folder}/{row.slug}/{row.slug}.html" data-names="{escape(" | ".join(names))}">{escape(title)}</a></li>')
    return "\n".join(items)


def render_not_found_page() -> str:
    css = digest((ASSETS / "search.css").read_bytes())[:16]
    page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>Page not found · Madhyasth Darshan studies</title><meta name="robots" content="noindex"/>
{favicon_link_tags()}
{THEME_BOOTSTRAP_SCRIPT}
<style>{THEME_MOTION_CSS}{SITE_CHROME_CSS}</style>
<link rel="stylesheet" href="/Assets/reader/search.css?v={css}"/>
<style>{PAGE_CSS}</style></head>
<body class="search-page">{site_home_and_tools(home_href="/Studies/index.html", studies_prefix="/Studies/")}
<main class="missing-page"><h1>There is no page at this address</h1>
<p>The address may be mistyped, or the page may have been renamed or removed.</p>
<section class="missing-suggestions" aria-labelledby="missing-suggestions" hidden><h2 id="missing-suggestions">You may be looking for</h2><ul></ul></section>
<div class="study-search"><form class="search-form" action="/Studies/search.html"><label for="missing-query">Search the text of the studies</label><div class="search-input-row"><input id="missing-query" name="q" type="search" maxlength="200" required/><button type="submit">Search</button></div></form></div>
<h2>Where to go from here</h2>
<ul><li><a href="/Studies/index.html#start-here">Start here</a>: a path through the studies in five stages</li>
<li><a href="/Studies/index.html?status=all#browse-studies" data-page="index studies applications">Browse all studies</a>, including those in progress</li>
<li><a href="/Studies/glossary.html" data-page="glossary">Glossary</a> of the Hindi and Sanskrit words</li></ul>
<h2>Studies you can read now</h2>
<ul class="missing-studies">
{_study_links()}
</ul>
<p>If a link on this site brought you here, please <a href="{REPORT}">tell us which one</a> (this needs a GitHub account).</p></main>
<script>{PAGE_SCRIPT}</script></body></html>
'''
    # An address can name a saved release (?r=). Release pages carry it into every
    # link, which from here would lead to more missing pages.
    return page.replace("<a ", "<a data-publication-live ")


def write_not_found_page() -> bool:
    return write_text_lf(OUTPUT, render_not_found_page())


def verify_not_found_page() -> list[str]:
    if OUTPUT.is_file() and OUTPUT.read_text(encoding="utf-8") == render_not_found_page():
        return []
    return ["Stale not-found page: 404.html. Rebuild it with: python Scripts/_build_not_found_page.py"]


def main() -> int:
    configure_utf8_stdio()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Report whether the page is current; write nothing")
    args = parser.parse_args()
    if args.check:
        errors = verify_not_found_page()
        print("\n".join(errors) or "Not-found page is current.")
        return bool(errors)
    print("Wrote 404.html" if write_not_found_page() else "Not-found page is already current.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
