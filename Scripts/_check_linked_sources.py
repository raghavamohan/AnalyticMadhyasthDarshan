#!/usr/bin/env python3
"""Check the works we link to instead of storing: still there, and still the same?

The quote check (`_quote_tool.py verify`) compares our quotes with the exact copy
we quoted from. This check looks at the other side: whether that copy is still what
a reader finds behind the link.

1. A work with a link-only row in References/r2-artifacts.json: its copy online must
   have the recorded SHA-256.
2. A web page that a study quotes: the quoted words must still be on the page.
3. With --links: every other outside link in the studies must still lead somewhere.

A site that refuses automated visits is never counted as fine. It is listed, and a
recorded work whose last check is more than a year old then needs a person.

Usage (from the repository root):

    python Scripts/_check_linked_sources.py                  # recorded works and quoted pages
    python Scripts/_check_linked_sources.py --links          # and all other outside links
    python Scripts/_check_linked_sources.py --accept "Nagel 1974"            # we reread it
    python Scripts/_check_linked_sources.py --accept "Nagel 1974" --by-hand  # site refuses programs

Exit codes: 0 nothing to do, 1 a person must look, 2 the check itself could not run.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import re
import socket
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Iterable

from _common import (
    BASE,
    _extract_pdf_pages,
    configure_utf8_stdio,
    find_phrase,
    html_to_text,
    parse_reference_registry,
    site_base_url,
    write_text_lf,
)
from _quote_verify import ExtractedQuote, collect_quotes
from _reference_store import LINK_ONLY, MANIFEST_PATH

USER_AGENT = "AnalyticMadhyasthDarshan-link-check/1"
MAX_BYTES = 80 * 1024 * 1024
MAX_AGE_DAYS = 365
TIMEOUT = 25
HOSTS_AT_ONCE = 12
PAUSE = 0.3  # Seconds between two visits to one site.

OK, CHANGED, GONE, DUE, UNSURE = "ok", "changed", "gone", "due", "unsure"
NEEDS_A_PERSON = (CHANGED, GONE, DUE)
HEADINGS = {
    CHANGED: "Changed since we quoted it",
    GONE: "No longer there",
    DUE: f"Not looked at for more than {MAX_AGE_DAYS} days, and the site refuses programs",
    UNSURE: "Could not be checked (the site refuses programs or did not answer)",
}


@dataclass(frozen=True)
class Page:
    status: int  # An HTTP status, 0 for no answer, -1 for no such site.
    body: bytes = b""
    note: str = ""


@dataclass(frozen=True)
class Result:
    state: str
    what: str
    url: str
    detail: str = ""


Fetch = Callable[[str], Page]


def _fetch_once(url: str) -> Page:
    parts = urllib.parse.urlsplit(url)
    path = urllib.parse.quote(parts.path, safe="/%:@!$&'()*+,;=~-._")
    query = urllib.parse.quote(parts.query, safe="=&%:/?@!$'()*+,;~-._")
    clean = urllib.parse.urlunsplit((parts.scheme, parts.netloc, path, query, ""))
    request = urllib.request.Request(clean, headers={"User-Agent": USER_AGENT, "Accept": "*/*"})
    try:
        # Some sites send a visitor round in circles until a cookie comes back.
        opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor())
        with opener.open(request, timeout=TIMEOUT) as response:
            body = response.read(MAX_BYTES + 1)
            if len(body) > MAX_BYTES:
                return Page(0, note="larger than this check reads")
            return Page(response.status, body, "" if response.status == 200 else f"HTTP {response.status}")
    except urllib.error.HTTPError as exc:
        return Page(exc.code, note=f"HTTP {exc.code}")
    except urllib.error.URLError as exc:
        if isinstance(exc.reason, socket.gaierror):
            return Page(-1, note="no site at this address")
        return Page(0, note=str(exc.reason))
    except Exception as exc:  # A half-read reply, a bad certificate, a malformed address.
        return Page(0, note=f"{type(exc).__name__}: {exc}")


def fetch(url: str) -> Page:
    """Visit an address; ask a second time before saying that something is wrong."""
    page = _fetch_once(url)
    if page.status != 200:
        time.sleep(2)
        page = _fetch_once(url)
    return page


def _missing(page: Page) -> bool:
    return page.status in {404, 410, -1}


def _cited_pages(quote: ExtractedQuote) -> str:
    match = re.search(r"\bpp?\.\s*([\dA-Za-z, –-]+)", quote.attribution or "")
    return match.group(1).strip(" ,") if match else ""


def _quotes_in(pages: list[tuple[int, str]], quotes: Iterable[ExtractedQuote]) -> str:
    """Say, for each quote from a work, whether a copy of it still has the words."""
    lines = []
    for quote in quotes:
        hit = find_phrase(pages, quote.phrase)
        found = f"found ({hit})" if hit and not hit.startswith("PARTIAL") else "NOT FOUND"
        cited = _cited_pages(quote)
        lines.append(f"{quote.study}{f', cited p. {cited}' if cited else ''}: {found}")
    return "; ".join(lines) or "no block quote depends on it; check the page numbers we cite"


def _read_copy(body: bytes, media_type: str) -> list[tuple[int, str]]:
    if media_type != "application/pdf":
        return [(1, html_to_text(body.decode("utf-8", errors="replace")))]
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "copy.pdf"
        path.write_bytes(body)
        return _extract_pdf_pages(path)


def check_recorded_work(row: dict, quotes: list[ExtractedQuote], today: datetime.date, get: Fetch) -> Result:
    name = " / ".join(row.get("tags") or []) or row["repo_path"]
    source = row["source"]
    pages = [(url, get(url)) for url in source["urls"]]
    for url, page in pages:
        if page.status == 200 and hashlib.sha256(page.body).hexdigest() == source["sha256"]:
            return Result(OK, name, url)
    for url, page in pages:
        if page.status == 200 and page.body.startswith(b"%PDF") == (source["media_type"] == "application/pdf"):
            try:
                detail = _quotes_in(_read_copy(page.body, source["media_type"]), quotes)
            except ValueError as exc:
                detail = str(exc)
            return Result(CHANGED, name, url, detail)
    if all(_missing(page) for _url, page in pages):
        return Result(GONE, name, pages[0][0], pages[0][1].note)
    checked = datetime.date.fromisoformat(row["linked"]["checked_on"])
    state = DUE if (today - checked).days > MAX_AGE_DAYS else UNSURE
    note = next(page.note or "the reply was not the document" for _url, page in pages if not _missing(page))
    return Result(state, name, pages[0][0], f"{note}; last checked {checked}")


def check_quoted_page(url: str, name: str, quotes: list[ExtractedQuote], get: Fetch) -> Result:
    page = get(url)
    if _missing(page):
        return Result(GONE, name, url, page.note)
    if page.status != 200:
        return Result(UNSURE, name, url, page.note)
    detail = _quotes_in(_read_copy(page.body, "text/html"), quotes)
    return Result(CHANGED if "NOT FOUND" in detail else OK, name, url, detail)


def check_link(url: str, where: str, get: Fetch) -> Result:
    """Ask doi.org about a DOI: publishers refuse programs, the DOI register does not."""
    doi = re.match(r"https?://(?:dx\.)?doi\.org/(10\..+)", url)
    page = get(f"https://doi.org/api/handles/{doi.group(1)}" if doi else url)
    if _missing(page):
        return Result(GONE, where, url, page.note)
    return Result(OK if page.status == 200 else UNSURE, where, url, page.note)


# One level of brackets inside an address, as in ".../S0140-6736(05)00001-2".
LINK_RE = re.compile(r"\]\(<?(https?://(?:[^\s()<>]|\([^\s()<>]*\))+)|<(https?://[^\s<>]+)>")
BARE_RE = re.compile(r"(?<![(<\[\"'])\bhttps?://(?:[^\s()<>\[\]\"'`|]|\([^\s()<>]*\))+")


def outside_links(paths: Iterable[Path]) -> dict[str, list[str]]:
    """Every outside address in these documents, with the documents that use it."""
    own = urllib.parse.urlsplit(site_base_url()).netloc
    found: dict[str, list[str]] = defaultdict(list)
    for path in paths:
        text = path.read_text(encoding="utf-8")
        urls = [first or second for first, second in LINK_RE.findall(text)] + BARE_RE.findall(text)
        for url in urls:
            url = url.split("#", 1)[0].rstrip(".,;:*_")
            if urllib.parse.urlsplit(url).netloc != own and path.stem not in found[url]:
                found[url].append(path.stem)
    return {url: names for url, names in found.items() if names}


def run(jobs: list[tuple[str, Callable[[], Result]]]) -> list[Result]:
    """Visit many sites at once, but each site one page at a time."""
    by_host: dict[str, list[Callable[[], Result]]] = defaultdict(list)
    for url, job in jobs:
        by_host[urllib.parse.urlsplit(url).netloc].append(job)

    def visit(host_jobs: list[Callable[[], Result]]) -> list[Result]:
        results = []
        for job in host_jobs:
            results.append(job())
            time.sleep(PAUSE)
        return results

    with ThreadPoolExecutor(HOSTS_AT_ONCE) as pool:
        groups = pool.map(visit, sorted(by_host.values(), key=len, reverse=True))
        return [result for group in groups for result in group]


def plan(data: dict, *, links: bool, today: datetime.date, get: Fetch) -> list[tuple[str, Callable[[], Result]]]:
    registry = parse_reference_registry()
    quotes: dict[Path, list[ExtractedQuote]] = defaultdict(list)
    on_page: dict[str, list[ExtractedQuote]] = defaultdict(list)
    for quote in collect_quotes(None, registry):
        if quote.tags and quote.tags[0] in registry:
            quotes[registry[quote.tags[0]]].append(quote)
        elif quote.link:
            on_page[quote.link].append(quote)

    jobs: list[tuple[str, Callable[[], Result]]] = []
    done: set[str] = set()
    for row in data["artifacts"]:
        target = row.get("target") or {}
        path = (BASE / row["repo_path"]).resolve()
        if target.get("storage") == LINK_ONLY:
            url = row["source"]["urls"][0]
            jobs.append((url, lambda row=row, own=quotes[path]: check_recorded_work(row, own, today, get)))
            done.update(row["source"]["urls"])
        elif target.get("storage") == "external-only-rights-review" and quotes[path.with_suffix(".md")]:
            on_page[target["public_url"]] += quotes[path.with_suffix(".md")]
    for url, own in on_page.items():
        name = (own[0].attribution or "").lstrip("> -—")
        jobs.append((url, lambda url=url, name=name, own=own: check_quoted_page(url, name, own, get)))
        done.add(url)
    if links:
        documents = sorted([*(BASE / "Studies").glob("*/*.md"), *(BASE / "Applications").glob("*/*.md")])
        for url, names in sorted(outside_links(documents).items()):
            if url not in done:
                where = ", ".join(names[:3]) + (f" and {len(names) - 3} more" if len(names) > 3 else "")
                jobs.append((url, lambda url=url, where=where: check_link(url, where, get)))
    return jobs


def report(results: list[Result]) -> str:
    lines = []
    for state, heading in HEADINGS.items():
        rows = sorted((r for r in results if r.state == state), key=lambda r: (r.what, r.url))
        if rows:
            lines += [f"### {heading}: {len(rows)}", ""]
            lines += [f"- {r.what}: {r.url}" + (f" ({r.detail})" if r.detail else "") for r in rows]
            lines.append("")
    fine = sum(r.state == OK for r in results)
    lines.append(f"{fine} of {len(results)} are fine.")
    return "\n".join(lines) + "\n"


def accept(tag: str, *, by_hand: bool, today: datetime.date, get: Fetch, path: Path = MANIFEST_PATH) -> int:
    """Record that a person has compared a work's current copy with what we quote."""
    data = json.loads(path.read_text(encoding="utf-8"))
    row = next((r for r in data["artifacts"] if tag in (r.get("tags") or [])
                and (r.get("target") or {}).get("storage") == LINK_ONLY), None)
    if row is None:
        print(f"{tag} is not a link-only work in {path.name}.")
        return 2
    source = row["source"]
    if not by_hand:
        page = get(source["urls"][0])
        if page.status != 200 or page.body.startswith(b"%PDF") != (source["media_type"] == "application/pdf"):
            print(f"Could not fetch {source['urls'][0]} ({page.note or 'the reply was not the document'}). "
                  "Read it in a browser and use --by-hand if nothing we cite has changed.")
            return 2
        source.update(bytes=len(page.body), sha256=hashlib.sha256(page.body).hexdigest())
    row["linked"]["checked_on"] = today.isoformat()
    write_text_lf(path, json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + "\n")
    print(f"Recorded {tag} as checked on {today}. Now run:\n"
          f'  python Scripts/_quote_tool.py verify --tags "{tag}"\n'
          "and correct any page number in the studies that has moved.")
    return 0


def main() -> int:
    configure_utf8_stdio()
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--links", action="store_true", help="also try every other outside link in the studies")
    parser.add_argument("--report", type=Path, help="write the result to this file as well")
    parser.add_argument("--accept", metavar="TAG", help="record the current copy after a person has reread it")
    parser.add_argument("--by-hand", action="store_true", help="with --accept: only record the date")
    args = parser.parse_args()
    today = datetime.date.today()
    if args.accept:
        return accept(args.accept, by_hand=args.by_hand, today=today, get=fetch)

    data = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    results = run(plan(data, links=args.links, today=today, get=fetch))
    if results and not any(r.state in {OK, CHANGED} for r in results):
        print("Nothing could be reached, so nothing was checked. Is there an internet connection?")
        return 2
    text = report(results)
    print(text, end="")
    if args.report:
        write_text_lf(args.report, text)
    return 1 if any(r.state in NEEDS_A_PERSON for r in results) else 0


if __name__ == "__main__":
    raise SystemExit(main())
