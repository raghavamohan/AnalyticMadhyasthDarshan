"""Print the book "A Formalization of Madhyasth Darshan" as a PDF beside its Markdown file.

Run:  python make-pdf.py      (about half a minute)

The conversion, the printing and the checks are those of the repository's own pipeline in Scripts/.
What is added here is what a book needs: parts and chapters that begin on a new page, page numbers in
the table of contents, small tables that stay whole, and a line spacing chosen chapter by chapter so
that no chapter ends with a few lines on a page of their own. Windows does not let a PDF be replaced
while it is open in a reader. The new print is then saved beside it with the ending .new.pdf.
"""
import html
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SCRIPTS = ROOT / "Scripts"
sys.path.insert(0, str(SCRIPTS))
sys.stdout.reconfigure(encoding="utf-8")

import fitz  # noqa: E402
from _convert_to_pdf import convert_to_html  # noqa: E402
from _pdf_metadata import normalize_study_pdf, stamp_for_markdown  # noqa: E402
from _verify_pdf_diagrams import verify_study_pdf_diagrams  # noqa: E402
from _verify_pdf_fenced_code import verify_study_pdf_fenced_code  # noqa: E402
from _verify_pdf_math import verify_study_pdf_math  # noqa: E402
from _verify_pdf_outline import verify_study_pdf_outline  # noqa: E402
from _verify_study_svgs import verify_study_svgs  # noqa: E402

BOOK = HERE / "A-Formalization-Of-Madhyasth-Darshan.md"
PDF = BOOK.with_suffix(".pdf")
SPARE = BOOK.with_suffix(".new.pdf")
BASE = BOOK.with_suffix(".base.html")
FRONT = 4       # spacing of the title page, so that the table of the parts stays on it
FEW = 9         # a last page with fewer lines than this is worth avoiding

# line height, space around a paragraph (pt), space inside a table cell (pt), from open to tight
SPACINGS = [(1.55, 3.0, 5.0), (1.52, 2.8, 4.7), (1.49, 2.5, 4.3), (1.46, 2.2, 3.9), (1.43, 2.0, 3.5)]

STYLE = """<style>
@media print {
  h1.part, h2.chapter { break-before: page; margin-top: 0; }
  h1.part + h2.chapter { break-before: avoid; margin-top: 14pt; }
  p:has(+ .table-scroll), p:has(> img) { break-after: avoid; }
  table.keep, .table-scroll:has(> table.keep) { break-inside: avoid; }
  .short { break-inside: avoid; }
  table.wide { font-size: 7.2pt; }
  table.wide th, table.wide td { padding: 3pt 3.2pt !important; }
  table.wide th { hyphens: manual !important; overflow-wrap: normal !important; word-break: normal !important; }
  .katex .after { font-family: Georgia, serif; font-size: 0.826em; }  /* a comma or stop stays on the line of its formula */
  blockquote { font-style: normal; background: #eef3f8; border-left-color: #1a5276; color: #222; margin-left: 0; }
  blockquote p { margin: 0 !important; }
  ul.book-toc { list-style: none; padding-left: 0; margin: 2pt 0 6pt 0; }
  ul.book-toc li { margin: 1.5pt 0; }
  ul.book-toc a { display: flex; align-items: baseline; color: #222; text-decoration: none; }
  ul.book-toc a .dots { flex: 1; border-bottom: 1px dotted #999; margin: 0 5pt; }
  ul.book-toc a .page { min-width: 18pt; text-align: right; }
""" + "".join(
    f"  .t{i} {{ line-height: {line}; }} .t{i} p {{ margin: {around}pt 0; }} .t{i} td, .t{i} th {{ padding: {cell}pt 7pt; }}\n"
    for i, (line, around, cell) in enumerate(SPACINGS)) + "}\n</style>\n"

HEAD = re.compile(r'<h1 class="part"[^>]*>(.*?)</h1>|<h2 class="chapter"[^>]*>(.*?)</h2>', re.S)
TABLE = re.compile(r"<table.*?</table>", re.S)
BLOCK = re.compile(r"<(p|li)\b([^>]*)>(.*?)</\1>", re.S)


def plain(text):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", text)).split())


def mark_table(match):
    """Many columns: small print. Few rows: keep on one page."""
    table = match.group(0)
    if table.split("</tr>")[0].count("<th") >= 8:
        return table.replace("<table", '<table class="wide"', 1)
    if table.count("<tr") <= 10 and ("katex" in table or len(re.sub(r"<[^>]+>", "", table)) <= 1500):
        return table.replace("<table", '<table class="keep"', 1)
    return table


def mark_short(match):
    """A paragraph of three lines would be split two and one, so it stays on one page."""
    tag, attributes, inside = match.groups()
    if "class=" in attributes or len(plain(inside)) > 300:
        return match.group(0)
    return f'<{tag} class="short"{attributes}>{inside}</{tag}>'


def shape(page, numbers, spacing):
    """Turn the converted page into a book. Returns the page and the titles of its parts and chapters."""
    first = page.index("</h1>") + 5
    head, rest = page[:first], page[first:]
    rest = re.sub(r"<h1([^>]*)>", r'<h1 class="part"\1>', rest)
    rest = re.sub(r'<h2([^>]*\bid="(?:\d|appendix|references|contents)[^"]*"[^>]*)>', r'<h2 class="chapter"\1>', rest)
    rest = BLOCK.sub(mark_short, TABLE.sub(mark_table, rest))
    rest = re.sub(r"(</span></span></span>)([,.;:)])", r'<span class="after">\2</span>\1', rest)
    page = head + rest

    start, stop = page.index('id="contents"'), page.index('<h1 class="part"')
    contents = re.sub(
        r'<a href="(#[^"]+)"[^>]*>(.*?)</a>',
        lambda m: f'<a href="{m.group(1)}"><span>{m.group(2)}</span><span class="dots"></span>'
                  f'<span class="page">{numbers.get(plain(m.group(2)), "")}</span></a>',
        page[start:stop], flags=re.S).replace("<ul>", '<ul class="book-toc">')
    page = page[:start] + contents + page[stop:]

    heads = list(HEAD.finditer(page))
    out = [page[:first], f'<div class="t{FRONT}">', page[first:heads[0].start()], "</div>"]
    at = heads[0].start()
    for head_, next_ in zip(heads, heads[1:]):
        title, body = plain(head_.group(1) or head_.group(2)), page[head_.end():next_.start()]
        out.append(page[at:head_.end()])
        out.append(f'<div class="t{spacing.get(title, 0)}">{body}</div>' if body.strip() and title != "Contents" else body)
        at = next_.start()
    out.append(page[at:])
    return "".join(out).replace("</head>", STYLE + "</head>", 1), [plain(h.group(1) or h.group(2)) for h in heads]


def last_pages(pdf, starts, titles):
    """For every part and chapter: how many pages it has and how many lines stand on the last of them."""
    foot = pdf[0].rect.height - 60
    heads = [(t, starts[t]) for t in titles if t in starts]
    firsts = sorted({p for _, p in heads})
    found = {}
    for title, page in heads:
        last = next((p - 1 for p in firsts if p > page), pdf.page_count)
        lines = {round(line["bbox"][3] / 4)
                 for block in pdf[last - 1].get_text("dict")["blocks"] for line in block.get("lines", [])
                 if line["bbox"][3] < foot and "".join(s["text"] for s in line["spans"]).strip()}
        found[title] = (last - page + 1, len(lines))
    return found


def print_book(tag, numbers, spacing):
    page, titles = shape(BASE.read_text(encoding="utf-8"), numbers, spacing)
    source, target = HERE / f"{BOOK.stem}.{tag}.html", HERE / f"{BOOK.stem}.{tag}.pdf"
    source.write_text(page, encoding="utf-8")
    subprocess.run(["node", str(SCRIPTS / "_html_to_pdf.js"), str(source), "", str(target), stamp_for_markdown(BOOK)],
                   check=True, cwd=ROOT, stdout=subprocess.DEVNULL)
    pdf = fitz.open(target)
    starts = {" ".join(title.split()): page_ for _, title, page_ in pdf.get_toc()}
    ends, count = last_pages(pdf, starts, titles), pdf.page_count
    pdf.close()
    return source, target, starts, ends, count, titles


def main():
    verify_study_svgs(BOOK)
    convert_to_html(BOOK, is_draft=False, include_web_chrome=True, output_path=BASE, update_search=False)
    scrap = [BASE]
    try:
        # the converter writes the formula fonts' path for a study, one folder deeper than this book
        BASE.write_text(BASE.read_text(encoding="utf-8").replace("url(../../Assets/", "url(../Assets/"), encoding="utf-8")
        titles = shape(BASE.read_text(encoding="utf-8"), {}, {})[1]
        with ThreadPoolExecutor(3) as pool:
            trials = list(pool.map(lambda i: print_book(f"trial{i}", {}, dict.fromkeys(titles, i)), range(len(SPACINGS))))
        scrap += [path for trial in trials for path in trial[:2]]
        spacing = {}
        for title in titles:
            lines = [trial[3][title][1] for trial in trials]
            spacing[title] = next((i for i, n in enumerate(lines) if n >= FEW), 0)

        numbers = {}
        for _ in range(4):                                             # until the numbers in the contents settle
            source, target, starts, ends, count, _titles = print_book("final", numbers, spacing)
            if starts == numbers:
                break
            numbers = starts
        scrap.append(source)
        try:
            made = target.replace(PDF)
            scrap.append(SPARE)
        except PermissionError:
            made = target.replace(SPARE)
            print(f"{PDF.name} is open in another program, so this print is in {made.name}")
        normalize_study_pdf(BOOK, made)

        faults = 0
        checks = [(verify_study_pdf_diagrams, {}), (verify_study_pdf_fenced_code, {}), (verify_study_pdf_outline, {}),
                  (verify_study_pdf_math, {"html_path": source})]
        for check, options in checks:
            try:
                check(BOOK, made, **options)
            except Exception as error:
                faults += 1
                print("FAULT", check.__name__, str(error)[:600])
        short = {t: n for t, (pages, n) in ends.items() if n < FEW and pages > 1}
        print(f"{made.name}: {count} pages, {made.stat().st_size / 1e6:.2f} MB, {faults} faults")
        if short:
            print("last page with few lines:", short)
        return 1 if faults else 0
    finally:
        for path in scrap:
            Path(path).unlink(missing_ok=True)


if __name__ == "__main__":
    sys.exit(main())
