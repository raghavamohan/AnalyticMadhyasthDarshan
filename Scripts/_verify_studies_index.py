#!/usr/bin/env python3
"""Verify Studies catalog JSON files and landing-page shell."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from _build_studies_index import (  # noqa: E402
    verify_catalog_bootstrap_sync,
    verify_index_shell_sync,
    verify_presentation_links_sync,
    verify_start_here_sync,
    verify_study_reads_sync,
)
from _theme_icons import verify_study_visuals_sync  # noqa: E402
from _build_discussion_pages import verify_discussion_pages  # noqa: E402
from _build_sitemap import verify_sitemap_sync  # noqa: E402
from _study_search import verify_search  # noqa: E402
from _build_reader_offline import verify_offline  # noqa: E402
from _build_glossary_page import verify_glossary_page  # noqa: E402
from _build_not_found_page import verify_not_found_page  # noqa: E402
from _publication_inventory import verify_publication_inventory  # noqa: E402
from _study_catalog import (  # noqa: E402
    verify_all_catalog_sync,
    verify_derived_catalogs_sync,
)


def collect_index_errors(*, shell: bool = True, catalog: bool = True) -> list[str]:
    """Every Studies-index check, in one place.

    Single source of truth so the PR-time gate and the master-push gate cannot
    drift apart. They did: _ci_study_pr.py ran only verify_all_catalog_sync()
    and verify_index_shell_sync(), and the latter calls strip_catalog_blocks(),
    so it structurally cannot see the inlined bootstrap. A status change that
    left Studies/index.html stale therefore passed its PR and failed only on the
    push to master, after the merge (#343). Add new checks here, not in a caller.
    """
    errors: list[str] = []
    if catalog:
        errors.extend(verify_all_catalog_sync())
        errors.extend(verify_publication_inventory())
        from _build_social_cards import verify_social_cards
        errors.extend(verify_social_cards())
    if shell:
        errors.extend(verify_index_shell_sync())
        errors.extend(verify_catalog_bootstrap_sync())
        errors.extend(verify_presentation_links_sync())
        errors.extend(verify_start_here_sync())
        errors.extend(verify_study_reads_sync())
        errors.extend(verify_study_visuals_sync())
        errors.extend(verify_discussion_pages())
        errors.extend(verify_sitemap_sync())
        errors.extend(verify_derived_catalogs_sync())
        errors.extend(verify_search())
        errors.extend(verify_offline())
        errors.extend(verify_glossary_page())
        errors.extend(verify_not_found_page())
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Verify Studies catalog JSON files and index.html landing-page shell.",
    )
    parser.add_argument(
        "--shell-only",
        action="store_true",
        help="Verify only the HTML/CSS/JS shell (skip catalog JSON vs README).",
    )
    parser.add_argument(
        "--catalog-only",
        action="store_true",
        help="Verify only catalog JSON vs README.md (skip shell).",
    )
    args = parser.parse_args()

    errors = collect_index_errors(
        shell=not args.catalog_only,
        catalog=not args.shell_only,
    )

    if errors:
        for err in errors:
            print(err, file=sys.stderr)
        return 1

    print("Studies index verification passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
