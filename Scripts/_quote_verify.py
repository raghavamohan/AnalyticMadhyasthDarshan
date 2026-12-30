"""Blockquote verification against local References/ files."""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

from _common import (
    AUTHOR_YEAR_PREFIXES,
    BASE,
    REFERENCES,
    STUDIES,
    TAG_ABBREVS,
    cache_key_for,
    find_phrase,
    iter_study_md_paths,
    load_reference_pages,
    parse_reference_registry,
    resolve_reference_path,
)

QUOTE_LINE = re.compile(r'^>\s*\*\*[“"](.+?)[”"]\*\*\s*$')
ATTR_LINE = re.compile(r'^>\s*[-—]\s*(.+)$')
AUTHOR_YEAR_TAG = re.compile(
    rf"\b({'|'.join(AUTHOR_YEAR_PREFIXES)})\s+(\d{{4}})\b"
)
# "- **SEP Moral Psychology** - Doris ... [title](https://...)" in "## References".
REFERENCE_ENTRY = re.compile(r"(?m)^[-*]\s+\*\*([^*]+)\*\*[^\n]*?\]\((https?://[^)\s]+)\)")
# Quotes in English from these two works come from our working translations.
ENGLISH_TEXT = {
    "KD": "References/Madhyasth-Darshan/KD-Karm-Darshan-English/KD-Karm-Darshan-English.pdf",
    "AA": "References/Madhyasth-Darshan/AA-Avartansheel-Arthshastra-English/AA-Avartansheel-Arthshastra-English.md",
}
# Results that mean nobody has compared the quote with its source.
UNCHECKED = {
    "SKIP_NO_TAG": "no source that we have on record is named under the quote",
    "SKIP_NO_LOCAL_FILE": "the source is not on record",
    "NOT_CHECKED": "the source could not be opened",
}


@dataclass(frozen=True)
class ExtractedQuote:
    study: str
    phrase: str
    attribution: str | None
    tags: tuple[str, ...]
    link: str | None = None  # The linked page, for a source that is not on record.


def clean_quote_text(text: str) -> str:
    text = text.replace("\u2013", "-").replace("\u2014", "-")
    text = re.sub(r"\*([^*]+)\*", r"\1", text)
    text = text.replace("…", "...")
    return text.strip()


def parse_tags_from_attribution(line: str, known: Iterable[str] = ()) -> list[str]:
    """Return the sources named under a quote, in the order in which they appear."""
    text = ATTR_LINE.sub(r"\1", line).strip()
    found = [(match.start(), -len(match.group(0)), f"{match.group(1)} {match.group(2)}")
             for match in AUTHOR_YEAR_TAG.finditer(text)]
    for tag in {*TAG_ABBREVS, *known}:
        found += [(match.start(), -len(tag), tag)
                  for match in re.finditer(rf"(?<!\w){re.escape(tag)}(?!\w)", text)]
    tags: list[str] = []
    end = 0
    for start, negative_length, tag in sorted(found):
        if start < end:  # Part of a longer name already taken.
            continue
        end = start - negative_length
        if tag not in tags:
            tags.append(tag)
    return tags


def linked_source(attribution: str | None, references: dict[str, str]) -> str | None:
    """Return the address that the study's own reference entry gives for a quote."""
    text = ATTR_LINE.sub(r"\1", attribution or "").strip()
    names = [name for name in references if re.match(rf"{re.escape(name)}(?!\w)", text)]
    return references[max(names, key=len)] if names else None


def extract_quotes_from_markdown(path: Path, known: Iterable[str] = ()) -> list[ExtractedQuote]:
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    references = dict(REFERENCE_ENTRY.findall(text))
    quotes: list[ExtractedQuote] = []
    index = 0
    while index < len(lines):
        match = QUOTE_LINE.match(lines[index])
        if match:
            # Quotes on consecutive lines share the source named below the last one.
            group = [match]
            while index + 1 < len(lines) and (match := QUOTE_LINE.match(lines[index + 1])):
                group.append(match)
                index += 1
            attribution: str | None = None
            tags: tuple[str, ...] = ()
            if index + 1 < len(lines) and ATTR_LINE.match(lines[index + 1]):
                attribution = lines[index + 1]
                tags = tuple(parse_tags_from_attribution(attribution, known))
                index += 1
            quotes += [
                ExtractedQuote(
                    study=path.stem,
                    phrase=clean_quote_text(item.group(1)),
                    attribution=attribution,
                    tags=tags,
                    link=None if tags else linked_source(attribution, references),
                )
                for item in group
            ]
        index += 1
    return quotes


def load_corpora(
    registry: dict[str, Path],
    tags_needed: set[str],
    unavailable: dict[str, str] | None = None,
) -> dict[str, list[tuple[int, str]]]:
    by_path: dict[Path, list[tuple[int, str]]] = {}
    corpora: dict[str, list[tuple[int, str]]] = {}
    for tag in sorted(tags_needed):
        logical_path = registry.get(tag)
        if logical_path is None:
            continue
        english = BASE / ENGLISH_TEXT.get(tag, "")
        try:
            path = english if english.is_file() else resolve_reference_path(tag)
        except FileNotFoundError as exc:
            if unavailable is None:
                raise
            unavailable[tag] = str(exc)
            continue
        if path not in by_path:
            try:
                label = path.relative_to(REFERENCES.parent)
            except ValueError:
                label = path
            print(f"Loading {label}...", flush=True)
            by_path[path] = load_reference_pages(path, cache_key_for(path))
            print(f"  {len(by_path[path])} page(s)", flush=True)
        corpora[tag] = by_path[path]
    return corpora


def verify_quote(
    quote: ExtractedQuote,
    registry: dict[str, Path],
    corpora: dict[str, list[tuple[int, str]]],
) -> tuple[str, str | None, list[str]]:
    if not quote.tags:
        return "SKIP_NO_TAG", None, []

    expected = quote.tags[0]
    if expected not in registry:
        return "SKIP_NO_LOCAL_FILE", expected, []
    if expected not in corpora:
        return "NOT_CHECKED", expected, []

    pages = corpora[expected]
    hit = find_phrase(pages, quote.phrase)
    other_hits: list[str] = []
    if not hit or hit.startswith("PARTIAL"):
        for tag, alt_pages in corpora.items():
            if tag == expected:
                continue
            alt = find_phrase(alt_pages, quote.phrase)
            if alt and not alt.startswith("PARTIAL"):
                other_hits.append(f"{tag}:{alt}")

    if hit and not hit.startswith("PARTIAL"):
        return "OK", f"{expected}:{hit}", other_hits
    if hit and hit.startswith("PARTIAL"):
        return "PARTIAL", f"{expected}:{hit}", other_hits
    if other_hits:
        return "WRONG_SOURCE", None, other_hits
    return "NOT_FOUND", None, other_hits


def collect_quotes(study_filter: str | None, known: Iterable[str] = ()) -> list[ExtractedQuote]:
    paths = iter_study_md_paths()
    if study_filter:
        slug = study_filter.removesuffix(".md")
        paths = [path for path in paths if path.parent.name == slug]
        if not paths:
            raise SystemExit(f"No study markdown found for: {study_filter}")
    quotes: list[ExtractedQuote] = []
    for path in paths:
        quotes.extend(extract_quotes_from_markdown(path, known))
    return quotes


def run_verify(study_filter: str | None = None, tag_filter: set[str] | None = None) -> int:
    registry = parse_reference_registry()
    if tag_filter:
        registry = {tag: path for tag, path in registry.items() if tag in tag_filter}

    quotes = collect_quotes(study_filter, registry)
    if tag_filter:
        quotes = [quote for quote in quotes if quote.tags and quote.tags[0] in tag_filter]

    tags_needed = {quote.tags[0] for quote in quotes if quote.tags and quote.tags[0] in registry}
    if tag_filter:
        tags_needed &= tag_filter

    print(f"Reference tags with local files: {', '.join(sorted(registry))}")
    print(f"Blockquotes to check: {len(quotes)}")
    print(f"Loading sources for tags: {', '.join(sorted(tags_needed)) or '(none)'}\n")

    unavailable: dict[str, str] = {}
    corpora = load_corpora(registry, tags_needed, unavailable)

    counts = {
        "OK": 0,
        "PARTIAL": 0,
        "WRONG_SOURCE": 0,
        "NOT_FOUND": 0,
        "SKIP_NO_TAG": 0,
        "SKIP_NO_LOCAL_FILE": 0,
        "NOT_CHECKED": 0,
    }
    unchecked: list[str] = []

    print("=== VERIFICATION RESULTS ===\n")
    for quote in quotes:
        status, found, other_hits = verify_quote(quote, registry, corpora)
        counts[status] += 1

        if status in UNCHECKED:
            reason = unavailable.get(found or "", UNCHECKED[status])
            if quote.link:
                reason = (f"we keep no copy; Scripts/_check_linked_sources.py looks for the words at {quote.link}")
            unchecked.append(f"({quote.study}) {quote.phrase[:70]}...\n     {(quote.attribution or 'no source named').lstrip('> ')}: {reason}")
            print(f"[{status}] ({quote.study}) {quote.phrase[:70]}...\n")
            continue

        print(f"[{status}] ({quote.study} / exp {quote.tags[0]}) {quote.phrase[:70]}...")
        if found:
            print(f"         found: {found}")
        if other_hits:
            print(f"         alt:   {', '.join(other_hits)}")
        print()

    checked = counts["OK"] + counts["PARTIAL"] + counts["WRONG_SOURCE"] + counts["NOT_FOUND"]
    print(
        "Summary: "
        f"checked={checked} "
        f"OK={counts['OK']} "
        f"PARTIAL={counts['PARTIAL']} "
        f"WRONG_SOURCE={counts['WRONG_SOURCE']} "
        f"NOT_FOUND={counts['NOT_FOUND']} "
        f"skipped_no_tag={counts['SKIP_NO_TAG']} "
        f"skipped_no_local_file={counts['SKIP_NO_LOCAL_FILE']} "
        f"not_checked={counts['NOT_CHECKED']}"
    )
    if unchecked:
        print(f"\nNOT CHECKED HERE: {len(unchecked)} quote(s). Compare them with their sources another way.")
        for item in unchecked:
            print(f"  - {item}")
    # A source that should open and does not is a failure, not a pass.
    return 1 if counts["NOT_CHECKED"] else 0
