---
name: add-technical-note
description: >-
  Add a technical or research note beside an existing study, including SVG,
  raster, Mermaid and math dependencies; generate its HTML/PDF and refresh the
  companion/publication inventory using the same scripts and checks as CI.
  Use for new Technical-Note-* or Research-Note-* companion Markdown documents,
  and for the Five-Minute-Version-* of a study.
---

# Add a technical or research note

1. Work on a feature branch under an existing Draft/Released study. Use a direct
   child of its directory, for example:

   ```text
   Studies/<Slug>/Technical-Note-<Name>.md
   Studies/<Slug>/Research-Note-<Name>.md
   ```

   The same layout works under `Applications/`. Choose a unique alphanumeric /
   hyphen name. These prefixes and a nonempty name make the note discoverable in
   My Submissions through `_companion_artifacts.py`. Planned parents have no
   public note/PDF inventory; complete first-draft registration first.

2. Author the note and its cited sources. It is a companion, with no independent
   catalog row and no `**Status:**` line (including custom/internal statuses), so
   its PDF is unwatermarked. Include its own `**Author:**` and `**Edited on:**`
   using real IST time from `Get-Date` in the AGENTS §1 format. PDF metadata reads
   the note's date; it does not inherit the parent's. Refresh the note's date
   when its content changes. Change the parent's date only when its own Markdown
   changes, including adding a link to the note.

   Follow the applicable study prose/reference rules. For a substantive synthesis
   or proposed model extension, use [review-study](../review-study/SKILL.md).
   Read the parent and directly relevant companion arguments to establish what
   the note adopts, develops or revises. When citations change, follow
   [check-references](../check-references/SKILL.md#companion-note-coverage),
   including direct note-link checks and applicable reference-usage inventories.
3. Keep figures and local embedded resources within the repository and reference
   them with relative paths. SVGs must be valid UTF-8 XML; use numeric XML entities
   for special characters as required by AGENTS §3. Include resources referenced
   inside SVGs in the same PR. The dependency graph follows these recursively.
   Mermaid/math use the pinned repository Node/Chrome pipeline.
4. Add the intended new Markdown and resources to the Git index as explained in
   [manage-studies: shared finish](../manage-studies/SKILL.md#shared-finish-before-review);
   discovery builders omit untracked Markdown. Generate and verify the note with
   its **path**, not the parent study slug:

   ```powershell
   python Scripts/_regenerate_pdf.py Studies/<Slug>/Technical-Note-<Name>.md
   ```

   This uses the same `_study_pdf_pipeline.py` producer as CI, producing tracked
   sibling HTML and an ignored PDF. It checks SVG validity, rendered Mermaid,
   fenced-code completeness, embedded KaTeX fonts and PDF outline. Complete the
   [rendered-page review](../regenerate-study-pdf/SKILL.md#visual-review)
   before finalization.
5. Complete [manage-studies: shared finish](../manage-studies/SKILL.md#shared-finish-before-review)
   without `--study` for a note-only change. Confirm the new note appears in the
   My Submissions registry, generated-PDF keys, search/offline data and the
   "Companion notes" list at the end of its study's page. Ordinary
   technical notes do not go in `companion-pipeline.json`; that manifest is for
   presenter MD/DOCX/JSON/PPTX ownership.
6. Commit the note, figures/resources, sibling HTML and finalization outputs in
   a `study-update` PR with `Study slug: <Slug>`. PDFs remain ignored. The coherent
   publication workflow builds/uploads the changed note and reuses unchanged
   study/deck PDFs. A figure shared with another Markdown document requires
   rendering that other consumer too.

## Five-minute version of a study

A study may have one short version for a first reading, beside it as
`Studies/<Slug>/Five-Minute-Version-<Slug>.md`. It follows the steps above, with
these differences:

- Its opening says which study it condenses and *condensed from the edition of
  <Month D, YYYY>*, the date in the study's `**Edited on:**`. The finalizer prints
  a reminder when the study has a later date. Check the short version against the
  study, correct it if needed, then move the edition date forward.
- It takes five minutes at most: about 1,150 words of prose. A test enforces this.
- It adds nothing of its own. Keep the study's balance of claims, objections and
  open questions, and its conclusion at the same strength. Read the whole study
  first, including Editorial Notes.
- Write in plain words, and explain each source term where it first appears. Link
  each part to the sections it condenses as `(<Slug>.html#section-id)`; the
  published-link check fails when a section id changes.
- It carries no bibliography. Sources stay in the study.

The home page cards, Start here and the line under the study's title link to it
automatically.

For later edits use [regenerate-study-pdf](../regenerate-study-pdf/SKILL.md).
For slide delivery scripts use
[update-presenters-companion](../update-presenters-companion/SKILL.md) instead.

## Companion-only deletion

To remove one or more notes/decks while keeping their parent study, use
[remove-study-companions](../remove-study-companions/SKILL.md).
The whole-study `_remove_study.py` command is exclusively for retirement of the
study and all its companions; it is not a companion-removal command.

For filename changes or moves between studies use [relocate-study-companion](../relocate-study-companion/SKILL.md). For restoration from merged history use [restore-study](../restore-study/SKILL.md).
