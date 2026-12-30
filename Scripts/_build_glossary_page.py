#!/usr/bin/env python3
"""Build Studies/glossary.html from the shared terms in Studies/glossary.json.

The same definitions appear as pop-ups inside the studies. This page lets a
reader browse them, look a word up in Hindi or English, and open the passages
that use it. Nothing on it is written by hand: edit glossary.json and rebuild.
"""
from __future__ import annotations

import argparse
import json
import re
import unicodedata
from functools import lru_cache
from html import escape
from urllib.parse import quote

from bs4 import BeautifulSoup

from _common import BASE, configure_utf8_stdio, write_text_lf
from _glossary_tooltips import load_glossary
from _publication_inventory import public_studies
from _common import favicon_link_tags
from _site_chrome import SITE_CHROME_CSS, THEME_BOOTSTRAP_SCRIPT, site_feed_link_tags, site_home_and_tools
from _study_passages import clean_text
from _study_search import ASSETS, DATA, digest
from _theme_icons import THEME_MOTION_CSS

OUTPUT = BASE / "Studies/glossary.html"
VARIES = "tradition-specific"

PAGE_CSS = """
.glossary-tools { position:sticky; top:0; z-index:2; padding:12px 0 8px; background:var(--search-bg); border-bottom:1px solid var(--search-edge); }
.glossary-tools label { display:block; margin-bottom:6px; font-weight:600; }
.glossary-tools input { box-sizing:border-box; width:100%; min-height:44px; padding:8px 12px; font:inherit; color:inherit; background:var(--search-bg); border:1px solid var(--search-edge); border-radius:6px; }
.glossary-letters { display:flex; flex-wrap:wrap; gap:0 2px; margin-top:6px; }
.glossary-letters a { min-width:32px; padding:6px 0; text-align:center; font-weight:600; }
.glossary-terms { margin:0; }
.glossary-term { padding:18px 0; border-bottom:1px solid var(--search-edge); scroll-margin-top:150px; }
.glossary-term:target { box-shadow:-12px 0 0 var(--search-bg),-15px 0 0 var(--search-link); }
.glossary-term dt { font-size:20px; line-height:1.35; }
.glossary-term dfn { font-style:italic; font-weight:700; }
.glossary-term dt span { font-size:16px; }
.glossary-term dd { margin:4px 0 0; }
.glossary-term dd p { margin:0 0 4px; }
.glossary-find { font-size:14px; }
@media (max-width: 640px) { .glossary-tools { position:static; } .glossary-term { scroll-margin-top:16px; } }
.glossary-studies { columns:2 280px; padding-left:20px; }
.glossary-studies li { break-inside:avoid; margin-bottom:6px; }
"""

PAGE_SCRIPT = """
(() => {
  const input = document.getElementById("glossary-filter"), list = document.querySelector(".glossary-terms");
  const status = document.getElementById("glossary-status"), letters = document.querySelector(".glossary-letters");
  const none = document.getElementById("glossary-none"), elsewhere = none.querySelector("a");
  const { fold, spellings } = window.AMDSearch;
  const terms = [...list.children].map((node, index) => ({
    node, index, name: fold(node.dataset.names), names: node.dataset.names.split(" | "), text: fold(node.dataset.names + " " + node.querySelector("dd p").textContent),
  }));
  const words = value => fold(value).split(/[^\\p{L}\\p{M}\\p{N}]+/u).filter(Boolean);
  // Every word must occur, in either spelling, at the start of some word.
  const has = (text, word) => [word, ...spellings(word)].some(form => (" " + fold(text).replace(/[^\\p{L}\\p{M}\\p{N}]+/gu, " ")).includes(" " + form));
  function filter() {
    const query = words(input.value);
    const found = terms.filter(term => query.every(word => has(term.text, word)));
    // The word itself first, then other names that contain it, then definitions that do.
    const rank = term => !query.length ? 0
      : term.names.some(name => words(name).length === query.length && query.every(word => has(name, word))) ? 2
      : query.every(word => has(term.name, word)) ? 1 : 0;
    found.sort((a, b) => rank(b) - rank(a) || a.index - b.index);
    list.replaceChildren(...found.map(term => term.node));
    letters.hidden = query.length > 0;
    none.hidden = found.length > 0;
    elsewhere.href = "search.html?q=" + encodeURIComponent(input.value.trim());
    status.textContent = query.length ? `${found.length} of ${terms.length} terms` : `${terms.length} terms`;
  }
  input.addEventListener("input", filter);
  // A link to one term must find it even while the list is filtered.
  window.addEventListener("hashchange", () => {
    if (input.value) { input.value = ""; filter(); document.getElementById(decodeURIComponent(location.hash.slice(1)))?.scrollIntoView(); }
  });
  document.querySelector(".glossary-tools").hidden = false;
  filter();
})();
"""


def _plain(value: str) -> str:
    """Text as passage search compares it (`fold` in Assets/reader/search.js)."""
    plain = re.sub("[\u0300-\u036f]", "", unicodedata.normalize("NFD", value)).lower()
    return re.sub("[‐‑–—]", "-", re.sub("[‘’]", "'", plain))


def fold(value: str) -> str:
    """The words alone, separated by single spaces."""
    return " ".join(re.findall(r"\w+", _plain(value)))


@lru_cache(maxsize=1)
def _published_text() -> str:
    """Every published passage, folded, for checking that a search link finds something."""
    passages = []
    for path in sorted(DATA.glob("study-*.json")):
        passages += [passage["text"] for passage in json.loads(path.read_text(encoding="utf-8"))["passages"]]
    return " \n ".join(map(_plain, passages))


@lru_cache(maxsize=None)
def _uses(phrase: str) -> int:
    """How often passage search would find the phrase: whole words, hyphens as written."""
    text, wanted = _published_text(), _plain(phrase)
    count, at = 0, text.find(wanted)
    while at >= 0:
        end = at + len(wanted)
        count += not (text[at - 1:at].isalnum() or text[end:end + 1].isalnum())
        at = text.find(wanted, end)
    return count


def glossary_entries() -> list[dict]:
    entries = []
    for term in load_glossary():
        display, definition = str(term["display"]), str(term["definition"])
        split = re.fullmatch(r"(.+?) \((.+)\)", display)
        name, meaning = split.groups() if split else (display, "")
        varies = meaning == VARIES
        meaning = "" if varies else meaning
        meanings = [part for part in meaning.split(" / ") if part]
        names = [*name.split(" / "), *map(str, term["match"])]
        # The pop-ups open with the word itself; here it is already the heading.
        label = re.match(r"(.{1,60}?) — (.+)", definition, re.S)
        if label and fold(label[1]) in {fold(item) for item in (*names, *meanings, meaning)}:
            definition = label[2][0].upper() + label[2][1:]
        searches = []
        for options in ([names] + [[part] for part in meanings]):
            best = max(options, key=_uses)
            if _uses(best) and fold(best) not in {fold(item) for item in searches}:
                searches.append(best)
        entries.append({"id": str(term["id"]), "name": name, "meaning": meaning, "varies": varies,
                        "definition": definition, "names": list(dict.fromkeys(names + meanings)), "searches": searches})
    return sorted(entries, key=lambda entry: (fold(entry["name"]), entry["id"]))


def study_glossaries() -> list[tuple[str, str]]:
    """(title, address) of the longer glossary inside each published study."""
    found = []
    for collection, slug in public_studies():
        page = BASE / collection / slug / f"{slug}.html"
        if not page.is_file():
            continue
        # Headings only: parsing sixteen whole studies would take seconds.
        headings = re.findall(r"<h[12]\b.*?</h[12]>", page.read_text(encoding="utf-8").split('<main id="main">', 1)[-1], re.S)
        title, *sections = BeautifulSoup("".join(headings), "html.parser").select("h1, h2[id]")
        heading = next((node for node in sections if re.search(r"\bglossary\b", node.get_text(), re.I)), None)
        if heading:
            prefix = "" if collection == "Studies" else f"../{collection}/"
            found.append((clean_text(title.get_text()), f"{prefix}{slug}/{slug}.html#{heading['id']}"))
    return sorted(found, key=lambda item: item[0].casefold())


def _search_link(phrase: str) -> str:
    query = f'"{phrase}"' if re.search(r"\W", phrase) else phrase
    return f'<a href="search.html?q={quote(query)}">{escape(phrase)}</a>'


def _entry_html(entry: dict) -> str:
    meaning = f' <span>{escape(entry["meaning"])}</span>' if entry["meaning"] else ""
    if entry["varies"]:
        meaning = " <span>meaning differs by tradition</span>"
    find = (f'<p class="glossary-find">Find in the studies: {" · ".join(map(_search_link, entry["searches"]))}</p>'
            if entry["searches"] else "")
    names = escape(" | ".join(entry["names"]), quote=True)
    return (f'<div class="glossary-term" id="{escape(entry["id"], quote=True)}" data-names="{names}">'
            f'<dt><dfn lang="hi-Latn">{escape(entry["name"])}</dfn>{meaning}</dt>'
            f'<dd><p>{escape(entry["definition"])}</p>{find}</dd></div>')


def render_glossary_page() -> str:
    entries = glossary_entries()
    letters: dict[str, str] = {}
    for entry in entries:
        letters.setdefault(fold(entry["name"])[0].upper(), entry["id"])
    index = "".join(f'<a href="#{escape(term, quote=True)}" aria-label="Terms starting with {letter}">{letter}</a>'
                    for letter, term in letters.items())
    studies = "\n".join(f'<li><a href="{escape(href, quote=True)}">{escape(title)}</a></li>' for title, href in study_glossaries())
    css, js = (digest((ASSETS / name).read_bytes())[:16] for name in ("search.css", "search.js"))
    terms = "\n".join(map(_entry_html, entries))
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>Glossary · Madhyasth Darshan studies</title><meta name="description" content="Short meanings of the Hindi and Sanskrit words used in the studies of Madhyasth Darshan, with links to the passages that use them."/>
<link rel="canonical" href="https://analyticmadhyasthdarshan.org/Studies/glossary.html"/>
{favicon_link_tags()}
{site_feed_link_tags()}
{THEME_BOOTSTRAP_SCRIPT}
<style>{THEME_MOTION_CSS}{SITE_CHROME_CSS}</style>
<link rel="stylesheet" href="../Assets/reader/search.css?v={css}"/>
<style>{PAGE_CSS}</style>
<script defer src="../Assets/reader/search.js?v={js}"></script></head>
<body class="search-page">{site_home_and_tools(home_href="index.html", studies_prefix="")}
<main><h1>Glossary</h1><p>Short meanings of the main Hindi and Sanskrit words in these studies, as Madhyasth Darshan uses them. Where a word belongs to Advaita Vedanta, or means something different there, the entry says so. They are the same definitions that open from the dotted-underlined words inside a study.</p>
<div class="glossary-tools" hidden><label for="glossary-filter">Find a word, in Hindi or English</label><input id="glossary-filter" type="search" maxlength="100" placeholder="e.g. samadhan or resolution" autocomplete="off"/>
<nav class="glossary-letters" aria-label="Terms by first letter">{index}</nav></div>
<p id="glossary-status" role="status" aria-live="polite">{len(entries)} terms</p>
<p id="glossary-none" hidden>No term matches. <a href="search.html">Look for it in the text of the studies</a>.</p>
<dl class="glossary-terms">
{terms}
</dl>
<h2 id="study-glossaries">Longer glossaries inside the studies</h2>
<p>Each study also explains the terms it uses, often with sources.</p>
<ul class="glossary-studies">
{studies}
</ul></main>
<script>document.addEventListener("DOMContentLoaded", () => {{{PAGE_SCRIPT}}});</script></body></html>
'''


def write_glossary_page() -> bool:
    return write_text_lf(OUTPUT, render_glossary_page())


def verify_glossary_page() -> list[str]:
    if OUTPUT.is_file() and OUTPUT.read_text(encoding="utf-8") == render_glossary_page():
        return []
    return ["Stale glossary page: Studies/glossary.html. Rebuild it with: python Scripts/_build_glossary_page.py"]


def main() -> int:
    configure_utf8_stdio()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Report whether the page is current; write nothing")
    args = parser.parse_args()
    if args.check:
        errors = verify_glossary_page()
        print("\n".join(errors) or "Glossary page is current.")
        return bool(errors)
    print("Wrote Studies/glossary.html" if write_glossary_page() else "Glossary page is already current.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
