# Contributor reliability

My Submissions provides browser draft recovery, previews, source comparisons,
and submission receipts. Public study documents are built before publication;
submission writes go through the Cloudflare Worker and GitHub. The API contract
is documented in [OpenAPI](../openapi/submissions.json) and the
[Worker guide](../infra/worker/README.md).

## Contributor workflow

- Sign in with GitHub for proposals and pull requests. Discussion email sign-in
  is separate. Proposals, submitted source and review conversations are public.
- Sign-in keeps the active proposal or source/revision workspace. Cancellation
  returns to that workspace when the signed OAuth state is valid. Expired
  sessions keep the draft and receipt; sign back in to the same account and
  check an unresolved receipt before retrying. Returning never submits work.
- Both forms stay locked until the signed-in account's drafts have loaded, because
  loading empties the forms first. If browser storage does not open, they unlock
  after at most eight seconds with an error message.
- Drafts save after a short pause, with an explicit saved/unsaved/error message.
  Each account, study, artifact filename and pull-request revision has its own
  workspace. **Start another proposal** creates an independent proposal draft.
- Text typed while a draft is being saved, just before the form changes to another
  draft, is saved with the draft it was typed in. When a button opens the other
  draft, both forms are locked until it is loaded. When a field changes the study or
  file, they are not, because a lock would take the keyboard focus away.
- Open **Saved contributor drafts on this browser** to resume a workspace,
  restore a JSON backup, remove an individual draft or clear this account's
  drafts. Older single-key drafts require explicit assignment to the signed-in
  account; they are never silently attributed to somebody using a shared device.
- **Recovery options** restores the latest saved draft or the earlier recovery
  copy. A stale tab cannot overwrite a newer saved version. Download its unsaved
  text first, then recover the saved copy to continue.
- Draft JSON backups contain the current editor text, source baseline, filename,
  presentation bytes and any unresolved receipt. They contain no session,
  GitHub credential or Turnstile token. Keep these files private if the draft is
  private. Import is restricted to the account identified in the backup.
- **Compare with loaded source** shows the changed region and line counts.
  A version conflict requires downloading the draft, loading current source,
  recovering the earlier draft and reconciling the comparison before resubmitting.
  Recovery keeps the newly loaded baseline for that comparison. This is a source
  comparison, not an automatic merge tool.
- Preview renders headings, emphasis, lists, quotes, fenced code, tables,
  KaTeX mathematics and Mermaid diagrams. Images are described without fetching
  them and links do not navigate. The publication pipeline still applies
  metadata, glossary/citation enrichment and PDF pagination. Python-Markdown and
  markdown-it share tested common syntax; unusual Markdown can differ. Review
  the generated CI artifacts before approving publication.
- A submission's workflow state is shown separately from Draft/Released
  catalog status and from whether the public site has caught up. Refresh reloads
  GitHub and `/.well-known/publication.json`, with a visible busy state. Cards
  state who acts next and display bounded reviewer
  feedback and failed-check summaries, with links to full reviews and logs.
  In-place portal revision continues to cover owned first-draft PRs; other PR
  branches can be edited on GitHub.

Browser storage is not encrypted and does not sync between devices. Another
person using the same browser profile can access it. Browser eviction or cleanup
can remove it, so downloadable backups remain necessary. IndexedDB keeps at most
100 contributor drafts and 64 MB including recovery copies. Markdown remains
limited to 2 MiB and presentations to 10 MiB by the submission API. Figure
attachments are capped at 2 MiB each, with up to 20 figures. Supplementary
figures and presenter Markdown share a 4 MiB base64-character budget
(approximately 3 MiB decoded); the full submission/revision JSON envelope is
limited to 20,000,000 UTF-8 bytes. Preview is
limited to 500,000 characters, 2,000 equations and 20 diagrams; oversized or
invalid previews leave the source available. Draft listings load metadata only,
without reading every presentation into memory.

## Submission receipts and deployment

Discussion comments and replies save separately in this browser by discussion
account, study and parent comment. Signed-out text uses a temporary browser
workspace and requires explicit recovery after email sign-in. A different
account cannot automatically load an account-owned draft. **Download current
text** preserves a backup when storage is unavailable or another tab conflicts.
Use the same browser/device as the draft. Email links open a confirmation page;
only an explicit confirmation POST consumes the single-use token. Existing
display names are unchanged by subsequent sign-ins. Discussion comment writes
are not contribution receipts: after an uncertain response, check the comments
before posting again.

Apply discussion D1 migration `0003_magic_return.sql` before deploying the
updated Worker. Legacy outstanding email links require requesting a new link;
existing sessions and comment ownership remain valid. Deploy the Worker before
the updated discussion pages through the normal protected workflows.

`POST /api/propose`, `/api/submit`, `/api/revise`, `/api/status-change`, and
`/api/delete-artifact` require a client-generated UUIDv4 `operationId`. The
browser persists it before sending. Read requests get
at most one network/gateway retry; contribution POSTs are never automatically
repeated. Existing authenticated origin, JSON and Turnstile checks remain.

The Worker binds `CONTRIBUTOR_OPERATIONS` to the `ContributorOperations`
Durable Object, using [SQLite-backed storage](https://developers.cloudflare.com/durable-objects/api/sqlite-storage-api/).
The `contributor-receipts-v1` migration
is included in `infra/worker/wrangler.toml`; the existing protected-branch
deployment provisions it. No new secret or manually created database is needed.
The deployment also synchronizes the existing security-header rule, adding only
the preview page to the frame allowlist and permitting embedded math fonts.
The existing Cloudflare token must have the zone-read/response-transform
permissions used by the repository’s security-header tool. Unchanged header
rules produce no write.
If the binding is unavailable, contribution writes return 503 before creating
anything on GitHub. Deploy the Worker and site through the normal merge workflow;
older open portal tabs must refresh to supply the new receipt and source fields.

One object per GitHub user serializes contribution attempts across devices.
An atomic storage transaction claims the operation and a content hash before
external writes. Completed attempts replay their original response. Different
content cannot reuse a receipt. Thirty new attempts per account per UTC hour
are allowed; checking or replaying existing receipts does not consume that quota.
Receipts retain only identifiers, hashes, timestamps and small result metadata,
not draft bodies or authentication tokens. Receipts are retained to prevent old
attempts from being replayed after an arbitrary expiry.

Before replacing an existing study, note, presentation, presenter companion, or figure, the Worker compares
`sourceSha` with the current GitHub blob. Status changes and deletions carry the
same source identifier. Revisions additionally use GitHub's `sha` update
condition, so a concurrent commit fails instead of being overwritten. Update
branches start from the checked base commit. A stale request returns `409` with
the current identifier in `details.currentSource`; binary merging is not
provided.

Contribution responses advertise both the edge policy (40 requests per IP per
10 seconds) and the account write policy (30 new attempts per UTC hour).
`RateLimit` reports remaining account capacity and reset time. A `429` includes
`Retry-After`; wait that many seconds and retry only when the receipt state says
the unchanged request is allowed. Checking or replaying an existing receipt
does not consume the account quota.

`GET /api/operation?id=…` checks a receipt scoped to the signed-in account and
returns one explicit state: `notStarted`, `inProgress`, `complete`, or
`uncertain`. Compatibility flags and completed result fields remain available
for existing clients. An
interrupted write is reconciled using an exact `Portal-Operation` marker in the
GitHub issue/PR or a matching revision commit. A result can be recovered after CI
adds another commit. A recovered PR missing its workflow label identifies that
maintainer action explicitly. A negative GitHub search is never treated as proof
that an issue was not created, because search indexing can lag.

If a receipt has not reached the server, retry **the same receipt and unchanged
content**. A delayed original request cannot then create a duplicate. An
unresolved earlier operation blocks another operation from that account.
Interrupted branches are retained rather than deleted. Their deterministic names
are `submission-<slug>-<operationId>`, `status-<slug>-<operationId>`, and
`deletion-<slug>-<operationId>`; the applicable branch is shown with unresolved
results.

Status and deletion actions have no editor draft, so the dashboard keeps their
small receipt and normalized request payload in account-scoped browser storage.
It never stores a Turnstile token. After reload, **Check action result** recovers
a completed pull request or preserves an unresolved receipt; **Retry same
action** is enabled only after the server reports `notStarted`.

GitHub and Cloudflare do not share a transaction. A Worker crash during validation,
an accepted file update that never reaches PR creation, or an unconfirmed issue
creation can require maintainer investigation. The portal deliberately retains
the receipt and refuses another write in these cases. Inspect the indicated
branch, issue/PR marker and commit history before any administrative repair;
do not delete the receipt simply because a search is empty. There is no public
endpoint that clears uncertain receipts. This is conservative duplicate
prevention, not a claim of exactly-once delivery or automatic recovery from every
GitHub outage.

## Verification and maintenance

Run `python Scripts/_test_contributor.py`, the normal enforced script suites,
and `npm test` plus `npx wrangler deploy --dry-run` in `infra/worker`. The route
fixtures use signed test sessions and mock upstream services; they never send
real proposals or pull requests. The discussions Worker's existing security
route check and bundle check also remain green.

For browser checks, run `python Scripts/_serve_contributor_fixture.py` and open
`http://127.0.0.1:8766/Studies/submit.html`. Its harness isolates the draft database
and replaces all API/Turnstile interactions. Select an account, delayed source,
or lost-response outcome using the fixture controls. To slow the draft store or the
sign-in check, set `fixture-store-delay` or `fixture-auth-delay` in session storage
to a number of milliseconds and reload. While `fixture-hold-writes` is set there, no
draft save finishes. Browser tests wait for `contributor.ready`
before they use a form. The standalone
`Studies/portal/draft-tests.html` uses a fresh temporary database and exercises
real IndexedDB conflicts, recovery checkpoints, attachment bytes and cleanup.
These fixtures are never linked from the contributor UI.

The sign-in regression suite defaults to the pinned Chromium renderer:
`node Scripts/_test_signin_browser.cjs`. For optional local WebKit verification on
Windows, install Playwright separately from the PDF toolchain and run the same
assertions in desktop and mobile/touch contexts:

```powershell
npm install --prefix tmp/webkit-verification --save-exact --no-audit --no-fund playwright@1.63.0
node tmp/webkit-verification/node_modules/playwright/cli.js install webkit
$env:NODE_PATH = (Resolve-Path 'tmp/webkit-verification/node_modules').Path
node Scripts/_test_signin_browser.cjs --webkit
node Scripts/_test_signin_browser.cjs --webkit --mobile
```

The fixture blocks external requests and uses mock email/authentication APIs.
Mobile emulation exercises WebKit with touch and a mobile viewport; it does not
establish real Safari/iOS or production email-return compatibility. CI continues
to run Chromium; optional WebKit dependencies and browser binaries stay local.

Preview libraries are vendored with licenses, versions and SHA-256 checksums in
`Studies/portal/vendor/manifest.json`. markdown-it has its own pinned package
lock; KaTeX matches the PDF toolchain, and Mermaid uses the existing pinned
browser bundle. The opaque preview iframe has a restrictive CSP, sanitized
author HTML, trusted-only math/diagram rendering and no network fetch access.
WOFF2 math fonts are embedded in the preview stylesheet so rendering does not
depend on cross-origin font permissions.

After editing portal assets, run `python Scripts/_build_contributor_assets.py`.
Its `--check` form verifies content-derived asset URLs. Portal libraries load
only when Preview opens; Mermaid loads only for diagram drafts. Portal changes
do not change the PDF renderer or require study PDF regeneration.
