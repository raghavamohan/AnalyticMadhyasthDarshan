# Complete site delivery

`src/index.js` serves one release manifest together with its static assets and
immutable generated PDFs. `release.js` is a development placeholder. The publisher
injects the complete manifest, the existing PDF serving module, and reference keys
as Worker modules; do not deploy this directory directly with the placeholder.

Build, canary, promotion, public-route migration, and rollback commands are
documented in [the CI runbook](../../.github/CI.md). Public delivery is live:
`SITE_RELEASES_ENABLED` is true, and catalog HTML carries `X-AMD-Release`.
Remaining Cloudflare follow-ups live in [PENDING.md](../../PENDING.md#infrastructure).
Do not treat GitHub Pages as the public HTML/PDF origin.

A browser that asks for an address the release does not hold receives `/404.html`
with status 404. Other clients, and withdrawn (410) or invalid (400) addresses, keep
a short text answer. `Scripts/_build_not_found_page.py` builds that page from the
catalogs and `Scripts/former-study-addresses.json`.

The Worker requires `ASSETS`, `GENERATED_PDFS`, and `REFERENCE_PDFS` bindings. All
file access is constrained by the release or approved reference inventory. Removal
drops canonical URLs; retained release URLs remain readable. There is no automatic
object deletion or retention expiry in this initial implementation.

Run `python Scripts/_test_site_release.py` from the repository root to exercise the
publisher failure paths and the real Worker against in-memory bindings.
