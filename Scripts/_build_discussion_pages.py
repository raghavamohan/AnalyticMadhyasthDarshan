#!/usr/bin/env python3
"""Generate per-study discussion.html pages plus shared discussion assets."""
from __future__ import annotations

import html
import json
import sys
from pathlib import Path
from urllib.parse import quote

SCRIPTS = Path(__file__).resolve().parent
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from _common import (  # noqa: E402
    APPLICATIONS,
    BASE,
    STUDIES,
    favicon_link_tags,
    site_base_url,
    write_text_lf,
)
from _discussion_assets import ASSET_VERSION  # noqa: E402
from _site_chrome import SITE_CHROME_CSS, THEME_BOOTSTRAP_SCRIPT, site_feed_link_tags, site_home_and_tools  # noqa: E402
from _theme_icons import THEME_MOTION_CSS, comments_loading_html, ui_icon_html  # noqa: E402
from _study_catalog import (  # noqa: E402
    CATALOG_TABLES,
    StudyRow,
    StudyStatus,
    StudyTable,
    display_title,
    has_approved_proposal_stub,
    load_catalog_rows,
)

FEEDBACK_ISSUES_URL = "https://github.com/raghavamohan/AnalyticMadhyasthDarshan/issues/new"
TURNSTILE_SITE_KEY = "0x4AAAAAADoBfrNV5lPeJQWO"
TURNSTILE_ACTION = "turnstile-spin-v1"
DISCUSSIONS_API_FALLBACK = "https://amd-discussions.raghavamohan.workers.dev"

ASSETS_DIRNAME = "assets"
DISCUSS_CSS_NAME = "discuss.css"
DISCUSS_JS_NAME = "discuss.js"

AUTH_BOOTSTRAP_SCRIPT = """<script>
(function(){
  var key="amd-discuss-auth-v1";
  try {
    var raw=sessionStorage.getItem(key);
    var cached=raw?JSON.parse(raw):null;
    var fresh=cached&&Date.now()-Number(cached.checkedAt||0)<300000;
    if(fresh&&typeof cached.loggedIn==="boolean"){
      window.__amdDiscussAuthBootstrap=cached;
      document.documentElement.setAttribute("data-discuss-auth",cached.loggedIn?"signed-in":"signed-out");
    }else if(raw){sessionStorage.removeItem(key);}
  } catch(e) {}
})();
</script>"""

AUTH_RENDER_BOOTSTRAP_SCRIPT = """<script>
(function(){
  var session=window.__amdDiscussAuthBootstrap;
  if(!session||session.loggedIn!==true)return;
  var button=document.getElementById("toolbar-auth-btn");
  var panel=document.getElementById("comment-panel");
  if(button){
    button.textContent="Sign out of discussions";
    button.classList.remove("btn-primary");
    button.setAttribute("aria-label","Sign out of discussion");
  }
  if(panel)panel.classList.remove("hidden");
})();
</script>"""


def assets_dir() -> Path:
    return STUDIES / ASSETS_DIRNAME


def feedback_href(title: str) -> str:
    issue_title = quote(f"Study feedback: {title}")
    return f"{FEEDBACK_ISSUES_URL}?template=study-feedback.yml&title={issue_title}"


def discussion_output_path(row: StudyRow) -> Path | None:
    if row.table == StudyTable.APPLIED:
        return APPLICATIONS / row.slug / "discussion.html"
    return STUDIES / row.slug / "discussion.html"


def _relative_links(row: StudyRow) -> dict[str, str | None]:
    has_read = row.has_pdf or has_approved_proposal_stub(row.slug)
    if row.table == StudyTable.APPLIED:
        return {
            "catalog": "../../Studies/index.html",
            "read": f"{row.slug}.html" if has_read else None,
            "pdf": f"{row.slug}.pdf" if has_read else None,
            "assets": "../../Studies/assets",
        }
    return {
        "catalog": "../index.html",
        "read": f"{row.slug}.html" if has_read else None,
        "pdf": f"{row.slug}.pdf" if has_read else None,
        "assets": "../assets",
    }


def _social_card_url(slug: str) -> str:
    """Absolute URL of the study's share card, or the site card if none exists."""
    base = site_base_url().rstrip("/")
    if (BASE / "Assets" / "Social" / f"{slug}.png").is_file():
        return f"{base}/Assets/Social/{quote(slug)}.png"
    return f"{base}/Assets/Social/og-default.png"


def _canonical_url(row: StudyRow) -> str:
    base = site_base_url().rstrip("/")
    if row.table == StudyTable.APPLIED:
        return f"{base}/Applications/{row.slug}/discussion.html"
    return f"{base}/Studies/{row.slug}/discussion.html"


def _toolbar_paper_links(links: dict[str, str | None]) -> str:
    if not links.get("read") or not links.get("pdf"):
        return ""
    return (
        f'          <a id="discuss-read-study" class="discuss-toolbar-link amd-action" href="{html.escape(links["read"])}">{ui_icon_html("learning")}Read the study</a>\n'
        f'          <a class="discuss-toolbar-link discuss-toolbar-download amd-action" href="{html.escape(links["pdf"])}" download>{ui_icon_html("download")}Download PDF</a>\n'
    )


def _submission_portal_href(row: StudyRow) -> str:
    if row.table == StudyTable.APPLIED:
        return "../../Studies/submit.html"
    return "../submit.html"


def _contributing_href(row: StudyRow) -> str:
    if row.table == StudyTable.APPLIED:
        return "../../CONTRIBUTING.md"
    return "../../CONTRIBUTING.md"


def _discussion_header_note(row: StudyRow, feedback: str) -> str:
    if row.status == StudyStatus.ONGOING:
        return (
            f'<p class="discuss-header-note" id="about-discussion">Questions and comments on this planned study. '
            f"Sign-in uses your email for posting identity only.</p>"
        )
    return (
        f'<p class="discuss-header-note" id="about-discussion">Questions and comments on this study. '
        f'Maintainer corrections via <a href="{html.escape(feedback)}" rel="noopener">GitHub Issues</a>. '
        f"Sign-in uses your email for posting identity only.</p>"
    )


def _approved_proposal_callout(row: StudyRow, links: dict[str, str | None]) -> str:
    title = display_title(row)
    submit_href = html.escape(_submission_portal_href(row))
    read_href = html.escape(links["read"] or f"{row.slug}.html")
    pdf_href = html.escape(links["pdf"] or f"{row.slug}.pdf")
    return f"""
  <section class="planned-callout" aria-labelledby="planned-callout-heading">
    <h2 id="planned-callout-heading">Approved proposal</h2>
    <p>An approved study proposal for <strong>{html.escape(title)}</strong> is available to read. The full analytic paper is not yet in the catalog as Draft; use the proposal to see scope, questions, and planned comparisons.</p>
    <p><a href="{read_href}">Read the proposal</a> &middot; <a href="{pdf_href}" download>Download proposal PDF</a> &middot; <a href="{submit_href}">My Submissions</a> to submit the full draft when ready.</p>
    <p>Use the comments below to discuss scope, sources, and comparisons before the full study is written.</p>
  </section>
"""


def _planned_study_callout(row: StudyRow) -> str:
    title = display_title(row)
    submit_href = html.escape(_submission_portal_href(row))
    contributing_href = html.escape(_contributing_href(row))
    return f"""
  <section class="planned-callout" aria-labelledby="planned-callout-heading">
    <h2 id="planned-callout-heading">Help shape this study</h2>
    <p>This paper is <strong>planned but not yet written</strong>. We are soliciting proposals from contributors who would like to author <strong>{html.escape(title)}</strong>.</p>
    <p>Use the comments below to discuss the <strong>scope</strong> of the study: which questions it should answer, what to include or leave out, which primary texts matter most, and how it should compare with other traditions. Your input here helps define the paper before anyone writes it.</p>
    <p>If you want to take on the study, follow our submission process on <a href="{submit_href}">My Submissions</a> &mdash; sign in with GitHub, propose the study, and wait for maintainer approval before submitting a draft. Read the <a href="{contributing_href}">contributor guide</a> before you start.</p>
  </section>
"""


DISCUSS_CSS = """:root {
  --bg: #f7f3ec;
  --surface: #fffdf9;
  --text: #2a241c;
  --text-muted: #5c5348;
  --accent: #1f5f8b;
  --accent-soft: #e8f1f8;
  --border: #ddd3c4;
  --radius: 10px;
}
* { box-sizing: border-box; }
body {
  margin: 0;
  font-family: "Segoe UI", system-ui, sans-serif;
  background: var(--bg);
  color: var(--text);
  line-height: 1.55;
}
a { color: var(--accent); }
.wrap { max-width: 820px; margin: 0 auto; padding: 16px 20px 48px; }
.discuss-header { margin-bottom: 16px; }
.discuss-toolbar {
  display: flex;
  flex-direction: column;
  gap: 8px;
  font-size: 13px;
  margin: 0 0 10px;
  padding: 10px 14px;
  border: 1px solid #d8d2c8;
  border-radius: 8px;
  background: rgba(247, 244, 239, 0.92);
  -webkit-backdrop-filter: blur(8px);
  backdrop-filter: blur(8px);
}
.discuss-toolbar-row {
  display: grid;
  align-items: center;
  gap: 8px 14px;
  grid-template-columns: minmax(0, 1fr) minmax(0, auto) minmax(0, 1fr);
}
.discuss-toolbar-back { grid-column: 1; justify-self: start; min-width: 0; }
.discuss-toolbar-actions {
  grid-column: 3;
  justify-self: end;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: flex-end;
  gap: 8px 12px;
  min-width: 0;
  text-align: right;
}
.discuss-toolbar-feedback { font-size: 12px; font-weight: 600; white-space: nowrap; }
.discuss-toolbar-download { min-width: 0; text-align: right; }
.discuss-toolbar-title {
  grid-column: 2;
  justify-self: center;
  text-align: center;
  margin: 0;
  min-width: 0;
  font-size: 14px;
  font-weight: 700;
  color: #2c241c;
  line-height: 1.35;
}
.comments-error { color: #5c5348; font-size: 15px; }
.comments-retry {
  font: inherit; font-weight: 600; color: #1a5276; background: none;
  border: none; padding: 0; cursor: pointer;
  text-decoration: underline; text-underline-offset: 2px;
}
.comments-retry:hover { color: #13405c; }
.comments-retry:focus-visible { outline: 2px solid #1a5276; outline-offset: 2px; border-radius: 3px; }
.discuss-toolbar-link { color: #1a5276; text-decoration: none; font-weight: 600; }
.discuss-toolbar-link:hover { color: #13405c; }
.discuss-toolbar-link:focus-visible { outline: 2px solid #1a5276; outline-offset: 2px; }
.discuss-toolbar-download::after { content: " \\2193"; font-weight: 700; }
.discuss-header-note { margin: 0; font-size: 0.82rem; color: var(--text-muted); line-height: 1.45; }
.btn-sm { padding: 5px 11px; font-size: 0.85rem; }
.btn-tiny { padding: 5px 11px; font-size: 0.82rem; }
.btn-auth { cursor: pointer; font: inherit; flex-shrink: 0; min-width: 64px; justify-content: center; }
.btn {
  display: inline-flex;
  align-items: center;
  padding: 8px 14px;
  border-radius: 999px;
  border: 1px solid var(--border);
  background: var(--surface);
  color: var(--text);
  text-decoration: none;
  font-size: 0.92rem;
  font-weight: 600;
  cursor: pointer;
  font-family: inherit;
}
.btn-primary { background: var(--accent); border-color: var(--accent); color: #fff; }
.btn:hover { filter: brightness(0.97); }
.btn:disabled { opacity: 0.55; cursor: not-allowed; }
.status-badge {
  display: inline-block;
  font-size: 0.75rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.04em;
  padding: 2px 8px;
  border-radius: 999px;
  background: var(--accent-soft);
  color: var(--accent);
  vertical-align: middle;
}
.status-badge--draft { background: #fff4e5; color: #9a6700; }
.status-badge--planned { background: #f5ebe0; color: #8b6914; }
.planned-callout {
  margin: 0 0 20px;
  padding: 18px 20px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-left: 4px solid #b45309;
  border-radius: var(--radius);
}
.planned-callout h2 { margin: 0 0 10px; font-size: 1.05rem; color: #92400e; }
.planned-callout p { margin: 0 0 10px; font-size: 0.95rem; color: var(--text); }
.planned-callout p:last-child { margin-bottom: 0; }
.auth-row { display: grid; gap: 10px; max-width: 420px; }
.auth-row label { display: grid; gap: 4px; font-size: 0.9rem; font-weight: 600; }
.auth-row input, .auth-row textarea {
  width: 100%;
  padding: 10px 12px;
  border: 1px solid var(--border);
  border-radius: 8px;
  font: inherit;
}
.auth-row textarea { min-height: 120px; resize: vertical; }
.turnstile-wrap { margin: 10px 0; min-height: 65px; }
.comments { list-style: none; padding: 0; margin: 0; display: grid; gap: 14px; }
.comment {
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 14px 16px;
  background: #fff;
}
.comment.is-new { box-shadow: 0 0 0 2px var(--accent-soft); }
.comment-meta {
  display: flex;
  justify-content: space-between;
  gap: 12px;
  font-size: 0.85rem;
  color: var(--text-muted);
  margin-bottom: 8px;
}
.comment-meta-main { display: flex; flex-wrap: wrap; gap: 8px 12px; align-items: baseline; }
.comment-permalink { color: var(--text-muted); text-decoration: none; font-weight: 700; opacity: 0.5; }
.comment-permalink:hover { color: var(--accent); opacity: 1; }
.comment-actions { display: inline-flex; gap: 8px; flex: 0 0 auto; }
.comment-action {
  border: 1px solid var(--border);
  background: var(--surface);
  color: var(--text-muted);
  border-radius: 999px;
  padding: 2px 10px;
  font: inherit;
  font-size: 0.78rem;
  font-weight: 600;
  cursor: pointer;
}
.comment-action:hover { color: var(--accent); border-color: #a5c4d9; background: var(--accent-soft); }
.comment-action--hide:hover { color: #9a6700; border-color: #e6c27a; background: #fff4e5; }
.comment-body { white-space: pre-wrap; word-break: break-word; }
.comment-body a { color: var(--accent); }
.comment-body code {
  font-family: Consolas, "Courier New", monospace;
  font-size: 0.9em;
  background: var(--accent-soft);
  padding: 1px 5px;
  border-radius: 4px;
}
.comment-children {
  list-style: none;
  margin: 14px 0 0;
  padding: 0 0 0 16px;
  border-left: 2px solid var(--border);
  display: grid;
  gap: 14px;
}
.comment-reply { margin-top: 12px; }
.reply-form { display: grid; gap: 8px; }
.reply-form textarea {
  width: 100%;
  min-height: 80px;
  padding: 8px 10px;
  border: 1px solid var(--border);
  border-radius: 8px;
  font: inherit;
  resize: vertical;
}
.new-divider {
  list-style: none;
  text-align: center;
  font-size: 0.74rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: #b45309;
  margin: 2px 0;
  position: relative;
}
.new-divider span { background: var(--bg); padding: 0 10px; position: relative; z-index: 1; }
.new-divider::before {
  content: "";
  position: absolute;
  left: 0;
  right: 0;
  top: 50%;
  border-top: 1px solid #e6c27a;
}
.comments-list-actions { margin-top: 16px; text-align: center; }
.comments-loading {
  border: 1px solid var(--border);
  border-radius: var(--radius);
  min-height: 40px;
  padding: 8px 12px;
  background: var(--surface);
  color: var(--text-muted);
  display: flex;
  align-items: center;
  font-size: 0.9rem;
}
""" + THEME_MOTION_CSS + SITE_CHROME_CSS + """
.comments-loading .amd-wait { width: 100%; }
.discuss-toolbar-home { grid-column: 1; justify-self: start; min-width: 0; }
.discuss-toolbar-home .site-chrome-nav { margin: 0; gap: 6px 12px; }
.discuss-toolbar-home .site-chrome-link { min-height: 32px; font-size: 13px; }
.discuss-toolbar-download::after { content: none; }
.alert { padding: 10px 12px; border-radius: 8px; margin-bottom: 12px; font-size: 0.92rem; }
.alert-error { background: #fdecea; color: #8a1f11; border: 1px solid #f5c2c0; }
.alert-success { background: #edf7ed; color: #1e4620; border: 1px solid #c8e6c9; }
.alert-info { background: var(--accent-soft); color: #13466a; border: 1px solid #c5dcee; }
.hidden { display: none !important; }
.action-panel {
  background: var(--surface);
  border: 2px solid var(--border);
  border-radius: var(--radius);
  padding: 14px 16px;
  margin-bottom: 20px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.03);
}
.action-panel h2 { margin: 0 0 10px; font-size: 1rem; }
.action-panel .auth-row { max-width: none; }
.action-panel article + article { margin-top: 14px; padding-top: 14px; border-top: 1px solid var(--border); }
.auth-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
.auth-sign-in-note { margin: 0 0 12px; font-size: 0.9rem; color: var(--text-muted); }
.compose-actions { display: flex; gap: 8px; margin-top: 16px; align-items: center; }
.comments-section { margin-top: 8px; }
.comments-section h2 { margin: 0 0 12px; font-size: 1rem; }
@media (max-width: 640px) {
  .discuss-toolbar-row { grid-template-columns: 1fr 1fr; }
  .discuss-toolbar-home { grid-column: 1; }
  .discuss-toolbar-actions { grid-column: 1 / -1; justify-self: stretch; justify-content: flex-end; }
  .discuss-toolbar-title { grid-column: 1 / -1; white-space: normal; }
  .discuss-toolbar-feedback { white-space: normal; }
}
@media (max-width: 600px) {
  .auth-grid { grid-template-columns: 1fr; }
}
"""


def _discuss_dark_css(root: str) -> str:
    child = f"{root} "
    return f"""{root} {{
    --bg: #171411;
    --surface: #211c18;
    --text: #f2ebe1;
    --text-muted: #b9aea0;
    --accent: #7ebbed;
    --accent-soft: #1a3344;
    --border: #3a322b;
  }}
  {child}.comment {{ background: #1a1613; }}
  {child}.alert-error {{ background: #3a1714; color: #ffb4a9; border-color: #7f2d25; }}
  {child}.alert-success {{ background: #142818; color: #a8d5a8; border-color: #2f5c31; }}
  {child}.btn-primary {{ color: #102030; }}
  {child}.auth-row input, {child}.auth-row textarea, {child}.reply-form textarea {{
    background-color: #26201b;
    color: var(--text);
    border-color: #433931;
  }}
  {child}.auth-row textarea:focus, {child}.auth-row input:focus, {child}.reply-form textarea:focus {{
    border-color: var(--accent);
    outline: none;
  }}
  {child}.discuss-toolbar {{ background: rgba(26, 24, 21, 0.92); border-color: #423b33; }}
  {child}.comments-error {{ color: #aca194; }}
  {child}.comments-retry {{ color: #7ebbed; }}
  {child}.comments-retry:hover {{ color: #b8daf3; }}
  {child}.discuss-toolbar-link {{ color: #7ebbed; }}
  {child}.discuss-toolbar-link:hover {{ color: #b8daf3; }}
  {child}.discuss-toolbar-title {{ color: #f5f1ec; }}
  {child}.planned-callout {{ background: #211c18; border-color: #3a322b; border-left-color: #d97706; }}
  {child}.planned-callout h2 {{ color: #fcd34d; }}
  {child}.new-divider {{ color: #f0c78a; }}
  {child}.new-divider::before {{ border-top-color: #6b4518; }}
"""


DISCUSS_CSS += (
    _discuss_dark_css('html[data-theme="dark"]')
    + "@media (prefers-color-scheme: dark) {\n"
    + _discuss_dark_css("html:not([data-theme])")
    + "}\n"
)


DISCUSS_JS = r"""(() => {
  const cfg = window.AMD_DISCUSS || {};
  const STUDY_SLUG = cfg.slug;
  const STUDY_TITLE = cfg.title;
  const SITE_HOST = cfg.siteHost;
  const API_FALLBACK = cfg.apiFallback;
  const TURNSTILE_SITE_KEY = cfg.turnstileSiteKey;
  const TURNSTILE_ACTION = cfg.turnstileAction;
  const PAGE_SIZE = 50;
  const AUTH_CACHE_KEY = "amd-discuss-auth-v1";

  const apiBase = () => (window.location.hostname === SITE_HOST ? "" : API_FALLBACK);

  const alertEl = document.getElementById("discuss-alert");
  const commentList = document.getElementById("comment-list");
  const commentsEmpty = document.getElementById("comments-empty");
  const commentsError = document.getElementById("comments-error");
  const commentsRetry = document.getElementById("comments-retry");
  const loadMoreWrap = document.getElementById("load-more-wrap");
  const loadMoreBtn = document.getElementById("load-more");
  const signInPanel = document.getElementById("sign-in-panel");
  const commentPanel = document.getElementById("comment-panel");
  const magicForm = document.getElementById("magic-link-form");
  const commentForm = document.getElementById("comment-form");
  const toolbarAuthBtn = document.getElementById("toolbar-auth-btn");
  const bootstrapSession = window.__amdDiscussAuthBootstrap;
  let currentSession = bootstrapSession && typeof bootstrapSession.loggedIn === "boolean"
    ? { loggedIn: bootstrapSession.loggedIn, isAdmin: Boolean(bootstrapSession.isAdmin) }
    : { loggedIn: false };
  let signInTurnstileWidgetId = null;
  let signInTurnstileTimer = null;
  let turnstileLoadPromise = null;
  let allComments = [];
  let nextOffset = 0;
  let hasMore = false;
  let initialLastSeen = null;
  const DISCUSS_SEEN_KEY = "amd-discuss-seen";
  const DISPLAY_NAME_KEY = "amd-discuss-name";
  let draftOwner = '', drafts = null, authVerified = false;
  const unsavedDrafts = new Set();
  let guestId = new URLSearchParams(location.search).get('discuss_draft');
  if (!/^[a-f0-9-]{36}$/i.test(guestId || '')) {
    try { guestId = sessionStorage.getItem('amd-discuss-guest'); } catch (_) {}
    if (!/^[a-f0-9-]{36}$/i.test(guestId || '')) guestId = crypto.randomUUID();
  }
  try { sessionStorage.setItem('amd-discuss-guest', guestId); } catch (_) {}
  const guestOwner = 'guest:' + guestId;
  const draftStatus = document.getElementById('discussion-draft-status');
  const draftList = document.getElementById('discussion-draft-list');
  const preferencePanel = document.getElementById('discussion-preferences');
  const preferenceCheckbox = document.getElementById('discussion-reply-email');
  const preferenceStatus = document.getElementById('discussion-preference-status');
  const moderatorPanel = document.getElementById('discussion-moderation');
  const reportDialog = document.getElementById('discussion-report-dialog');
  let reportTarget = '', reportOffset = 0, noteOffset = 0;
  const draftStore = () => drafts || (drafts = AMDDiscussionDrafts.create(localStorage, STUDY_SLUG));
  const saveDraft = (parent = '', body = commentForm.body.value) => {
    if (!authVerified || !draftOwner) return;
    try { draftStore().put(draftOwner, parent, body); unsavedDrafts.delete(parent); draftStatus.textContent = 'Saved in this browser. Sign-in never posts your text automatically.'; }
    catch (error) { unsavedDrafts.add(parent); draftStatus.textContent = error.message + ' Download your text before leaving.'; throw error; }
  };
  const saveVisibleDrafts = () => {
    saveDraft();
    commentList.querySelectorAll('.reply-form').forEach(form => saveDraft(form.closest('.comment-reply').dataset.replyFor, form.body.value));
  };
  const paintDrafts = () => {
    draftList.replaceChildren();
    if (!authVerified) return;
    try {
      const owned = draftStore().list(draftOwner);
      const guests = currentSession.loggedIn ? draftStore().list(guestOwner) : [];
      for (const row of [...owned, ...guests]) {
        const button = document.createElement('button'); button.type = 'button'; button.className = 'btn btn-tiny';
        button.textContent = (row.owner === guestOwner && currentSession.loggedIn ? 'Recover pre-sign-in ' : 'Recover saved ') + (row.parent ? 'reply' : 'comment');
        button.onclick = () => {
          if (!confirm('Recover this text into the current composer? Confirm it belongs to you. Download any current text first.')) return;
          try {
            if (row.parent) { openReply(row.parent, true); const form = commentList.querySelector(`.comment-reply[data-reply-for="${CSS.escape(row.parent)}"] .reply-form`); if (!form) throw new Error('Load the original comment before recovering this reply.'); form.body.value = row.body; }
            else { commentForm.body.value = row.body; commentForm.body.focus(); }
            saveDraft(row.parent, row.body);
            if (row.owner !== draftOwner) draftStore().put(row.owner, row.parent, '');
            paintDrafts();
          } catch (error) { showAlert('error', error.message); }
        };
        draftList.append(button, ' ');
      }
    } catch (error) { draftStatus.textContent = error.message; }
  };
  commentForm.addEventListener('input', () => { try { saveDraft(); } catch (_) {} });
  commentList.addEventListener('input', event => { const form = event.target.closest('.reply-form'); if (form) { try { saveDraft(form.closest('.comment-reply').dataset.replyFor, form.body.value); } catch (_) {} } });
  addEventListener('pagehide', () => { try { saveVisibleDrafts(); } catch (_) {} });
  addEventListener('beforeunload', event => { if (unsavedDrafts.size) { event.preventDefault(); event.returnValue = ''; } });
  document.getElementById('discussion-download-draft').onclick = () => {
    const text = [commentForm.body.value, ...Array.from(commentList.querySelectorAll('.reply-form')).map(form => 'Reply to ' + form.closest('.comment-reply').dataset.replyFor + '\n' + form.body.value)].join('\n\n');
    const url = URL.createObjectURL(new Blob([text], {type:'text/plain'}));
    const a = document.createElement('a'); a.href = url; a.download = STUDY_SLUG + '-discussion-draft.txt'; a.click();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  };
  const readStudy = document.getElementById("discuss-read-study");
  if (readStudy && /^#[^#\s]+$/.test(location.hash)) {
    try {
      const url = new URL(readStudy.getAttribute("href") || readStudy.href, location.href);
      url.hash = location.hash;
      readStudy.href = url.pathname + url.search + url.hash;
    } catch {
      // Keep the unhashed study link if the current location cannot be parsed.
    }
  }

  const readDiscussSeenMap = () => {
    try {
      return JSON.parse(localStorage.getItem(DISCUSS_SEEN_KEY) || "{}");
    } catch {
      return {};
    }
  };

  const lastSeenForSlug = () => Number(readDiscussSeenMap()[STUDY_SLUG] || 0);

  const markDiscussionSeen = (comments) => {
    if (!Array.isArray(comments) || !comments.length) return;
    const latest = comments.reduce(
      (max, item) => Math.max(max, Number(item.createdAt) || 0),
      0,
    );
    if (!latest) return;
    try {
      const seen = readDiscussSeenMap();
      seen[STUDY_SLUG] = Math.max(Number(seen[STUDY_SLUG] || 0), latest);
      localStorage.setItem(DISCUSS_SEEN_KEY, JSON.stringify(seen));
    } catch {
      // ignore storage errors
    }
  };

  // fetch() rejects with "Failed to fetch" / "Load failed" / "NetworkError"
  // depending on the browser. None of those mean anything to a reader, and the
  // only useful advice is the same in every case.
  const readableError = (err) => {
    const raw = (err && err.message) || "";
    if (!raw || err instanceof TypeError || /failed to fetch|networkerror|load failed|network request failed/i.test(raw)) {
      return "Could not reach the discussion service. Check your connection and try again.";
    }
    return raw;
  };

  const showAlert = (kind, message) => {
    alertEl.className = `alert alert-${kind}`;
    alertEl.textContent = message;
    alertEl.classList.remove("hidden");
  };

  const loadTurnstile = () => {
    if (window.turnstile) return Promise.resolve(window.turnstile);
    if (!turnstileLoadPromise) {
      turnstileLoadPromise = new Promise((resolve, reject) => {
        const script = document.createElement("script");
        script.src = "https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit";
        script.async = true;
        script.dataset.discussTurnstile = "true";
        script.onload = () => window.turnstile
          ? resolve(window.turnstile)
          : reject(new Error("Could not load the verification check. Check your connection and try again."));
        script.onerror = () => reject(new Error("Could not load the verification check. Check your connection and try again."));
        document.head.appendChild(script);
      }).catch((err) => {
        turnstileLoadPromise = null;
        throw err;
      });
    }
    return turnstileLoadPromise;
  };

  const signInTurnstileEl = () => document.getElementById("sign-in-turnstile");

  const resetSignInTurnstileContainer = () => {
    const wrap = signInPanel?.querySelector(".turnstile-wrap");
    if (!wrap) return;
    wrap.innerHTML = `<div id="sign-in-turnstile" class="cf-turnstile" data-sitekey="${TURNSTILE_SITE_KEY}" data-action="${TURNSTILE_ACTION}"></div>`;
  };

  const destroySignInTurnstile = () => {
    const turnstile = window.turnstile;
    if (!turnstile) {
      signInTurnstileWidgetId = null;
      return;
    }
    if (signInTurnstileWidgetId == null) return;
    try {
      turnstile.remove(signInTurnstileWidgetId);
    } catch {
      // ignore stale widget ids
    }
    signInTurnstileWidgetId = null;
  };

  const mountSignInTurnstile = () => {
    if (!signInPanel || signInPanel.classList.contains("hidden")) return;
    loadTurnstile().then((turnstile) => {
      if (signInPanel.classList.contains("hidden")) return;
      let widget = signInTurnstileEl();
      if (!widget) {
        resetSignInTurnstileContainer();
        widget = signInTurnstileEl();
      }
      if (!widget) return;
      if (signInTurnstileWidgetId != null) {
        try {
          turnstile.remove(signInTurnstileWidgetId);
        } catch {
          // ignore stale widget ids
        }
        signInTurnstileWidgetId = null;
      }
      signInTurnstileWidgetId = turnstile.render(widget, {
        sitekey: TURNSTILE_SITE_KEY,
        action: TURNSTILE_ACTION,
        theme: "auto",
        "refresh-expired": "auto",
      });
    }).catch((err) => showAlert("error", readableError(err)));
  };

  const scheduleSignInTurnstile = () => {
    if (signInTurnstileTimer) clearTimeout(signInTurnstileTimer);
    signInTurnstileTimer = setTimeout(() => {
      signInTurnstileTimer = null;
      requestAnimationFrame(() => mountSignInTurnstile());
    }, 150);
  };

  const showSignInPanel = () => {
    signInPanel.classList.remove("hidden");
    destroySignInTurnstile();
    resetSignInTurnstileContainer();
    scheduleSignInTurnstile();
    signInPanel.scrollIntoView({ behavior: "smooth", block: "start" });
    const emailInput = magicForm.querySelector('input[name="email"]');
    if (emailInput) emailInput.focus();
  };

  const hideSignInPanel = () => {
    signInPanel.classList.add("hidden");
    destroySignInTurnstile();
    resetSignInTurnstileContainer();
  };

  const showCommentPanel = () => {
    hideSignInPanel();
    commentPanel.classList.remove("hidden");
  };

  const hideCommentPanel = () => {
    commentPanel.classList.add("hidden");
  };

  const openLoginFlow = () => {
    showSignInPanel();
  };

  const handleLogout = async () => {
    try {
      saveVisibleDrafts();
      await fetchJson("/api/discuss-auth/logout", { method: "POST", body: "{}" });
      setAuthUi({ loggedIn: false });
      await loadComments();
    } catch (err) {
      showAlert("error", readableError(err));
    }
  };

  toolbarAuthBtn.addEventListener("click", () => {
    if (currentSession.loggedIn) {
      handleLogout();
      return;
    }
    openLoginFlow();
  });

  const params = new URLSearchParams(window.location.search);
  const discussError = params.get("discuss_error");
  if (discussError) {
    showAlert("error", discussError);
    showSignInPanel();
    params.delete("discuss_error");
    const clean = params.toString();
    history.replaceState(null, "", clean ? `?${clean}` : window.location.pathname);
  }

  const fetchJson = async (path, options = {}) => {
    const commentWrite = options.method === 'POST' && path.endsWith('/comments');
    let response;
    try { response = await fetch(apiBase() + path, {
      credentials: "include",
      headers: { "Content-Type": "application/json", ...(options.headers || {}) },
      ...options,
    }); } catch (error) {
      if (commentWrite) throw new Error('Could not confirm whether your comment was posted. Your text is kept. Reload the comments and check before posting again.');
      throw error;
    }
    const data = await response.json().catch(() => ({}));
    if (!response.ok) {
      if (response.status === 401) {
        try { saveVisibleDrafts(); } catch (_) {}
        toolbarAuthBtn.textContent = 'Sign in with email';
        currentSession = {loggedIn:false};
        preferencePanel.classList.add('hidden'); moderatorPanel.classList.add('hidden');
        document.getElementById('discussion-reports').replaceChildren();
        document.getElementById('discussion-notes').replaceChildren();
        showSignInPanel();
      }
      const message = typeof data.error === "string" ? data.error : data.error?.message || data.message;
      const retryAfter = response.headers.get("Retry-After");
      const guidance = response.status === 429 && retryAfter
        ? ` Retry after ${retryAfter} seconds.`
        : "";
      throw new Error((message || `Request failed (${response.status})`) + guidance + (commentWrite && response.status >= 500 ? ' Check the comments before posting again; your text is kept.' : ''));
    }
    return data;
  };

  const turnstileToken = () =>
    signInTurnstileEl()?.closest("form")?.querySelector('input[name="cf-turnstile-response"]')?.value
    || magicForm.querySelector('input[name="cf-turnstile-response"]')?.value
    || "";

  const resetSignInTurnstile = () => {
    if (signInTurnstileWidgetId != null) {
      const turnstile = window.turnstile;
      if (!turnstile) {
        signInTurnstileWidgetId = null;
        scheduleSignInTurnstile();
        return;
      }
      try {
        turnstile.reset(signInTurnstileWidgetId);
      } catch {
        destroySignInTurnstile();
        resetSignInTurnstileContainer();
        scheduleSignInTurnstile();
      }
      return;
    }
    scheduleSignInTurnstile();
  };

  const formatWhen = (ms) => {
    try {
      return new Date(Number(ms)).toLocaleString(undefined, {
        dateStyle: "medium",
        timeStyle: "short",
      });
    } catch {
      return "";
    }
  };

  const escapeHtml = (value) => String(value)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");

  const renderMarkdown = (raw) => {
    let text = escapeHtml(raw == null ? "" : raw);
    const codes = [];
    text = text.replace(/`([^`]+)`/g, (m, code) => {
      codes.push(code);
      return `\u0000CODE${codes.length - 1}\u0000`;
    });
    text = text.replace(
      /\[([^\]]+)\]\((https?:\/\/[^\s)]+)\)/g,
      (m, label, url) => `<a href="${url}" target="_blank" rel="noopener nofollow">${label}</a>`,
    );
    text = text.replace(
      /(^|[\s(])(https?:\/\/[^\s<]+)/g,
      (m, pre, url) => `${pre}<a href="${url}" target="_blank" rel="noopener nofollow">${url}</a>`,
    );
    text = text.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
    text = text.replace(/(^|[^*])\*([^*\n]+)\*(?!\*)/g, "$1<em>$2</em>");
    text = text.replace(/(^|[^_])_([^_\n]+)_(?!_)/g, "$1<em>$2</em>");
    text = text.replace(/\u0000CODE(\d+)\u0000/g, (m, i) => `<code>${codes[Number(i)]}</code>`);
    return text;
  };

  const commentActionButtons = (item) => {
    const parts = [];
    if (currentSession.loggedIn) {
      parts.push(`<button type="button" class="comment-action comment-action--reply" data-action="reply" data-comment-id="${escapeHtml(item.id)}">Reply</button>`);
      if (!item.canDelete) parts.push(`<button type="button" class="comment-action" data-action="report" data-comment-id="${escapeHtml(item.id)}">Report</button>`);
    }
    if (item.canDelete) {
      parts.push(`<button type="button" class="comment-action comment-action--delete" data-action="delete" data-comment-id="${escapeHtml(item.id)}">Delete</button>`);
    }
    if (item.canHide) {
      parts.push(`<button type="button" class="comment-action comment-action--hide" data-action="hide" data-comment-id="${escapeHtml(item.id)}">Hide</button>`);
    }
    return parts.join("");
  };

  const buildTree = (comments) => {
    const byId = new Map();
    comments.forEach((c) => byId.set(c.id, { ...c, children: [] }));
    const roots = [];
    byId.forEach((node) => {
      const parent = node.parentId ? byId.get(node.parentId) : null;
      if (parent) {
        parent.children.push(node);
      } else {
        roots.push(node);
      }
    });
    return roots;
  };

  const renderCommentNode = (node, lastSeen) => {
    const isNew = lastSeen && Number(node.createdAt) > lastSeen;
    const idAttr = escapeHtml(node.id);
    const actions = commentActionButtons(node);
    const actionsHtml = actions ? `<span class="comment-actions">${actions}</span>` : "";
    const childrenHtml = node.children.length
      ? `<ul class="comment-children">${node.children.map((c) => renderCommentNode(c, lastSeen)).join("")}</ul>`
      : "";
    return `<li class="comment${isNew ? " is-new" : ""}" id="c-${idAttr}" data-comment-id="${idAttr}">
        <div class="comment-meta">
          <span class="comment-meta-main">
            <strong>${escapeHtml(node.authorName || "Reader")}</strong>
            <time datetime="${node.createdAt}">${formatWhen(node.createdAt)}</time>
            <a class="comment-permalink" href="#c-${idAttr}" aria-label="Permalink to this comment" title="Permalink">#</a>
          </span>
          ${actionsHtml}
        </div>
        <div class="comment-body">${renderMarkdown(node.body)}</div>
        <div class="comment-reply hidden" data-reply-for="${idAttr}"></div>
        ${childrenHtml}
      </li>`;
  };

  const updateLoadMore = () => {
    if (!loadMoreWrap) return;
    loadMoreWrap.classList.toggle("hidden", !hasMore);
  };

  const showCommentsLoading = () => {
    commentsEmpty.classList.add("hidden");
    if (commentsError) commentsError.classList.add("hidden");
    commentList.setAttribute("aria-busy", "true");
    commentList.innerHTML = COMMENTS_LOADING_HTML;
  };

  const renderComments = () => {
    commentList.removeAttribute("aria-busy");
    if (!allComments.length) {
      commentList.innerHTML = "";
      commentsEmpty.classList.remove("hidden");
      updateLoadMore();
      return;
    }
    commentsEmpty.classList.add("hidden");
    const lastSeen = initialLastSeen || 0;
    const roots = buildTree(allComments);
    const anyOld = roots.some((n) => Number(n.createdAt) <= lastSeen);
    const html = [];
    let dividerPlaced = false;
    roots.forEach((node) => {
      if (lastSeen && anyOld && !dividerPlaced && Number(node.createdAt) > lastSeen) {
        html.push(`<li class="new-divider"><span>New since your last visit</span></li>`);
        dividerPlaced = true;
      }
      html.push(renderCommentNode(node, lastSeen));
    });
    commentList.innerHTML = html.join("");
    updateLoadMore();
    paintDrafts();
  };

  const setAuthUi = (session) => {
    const nextOwner = session?.loggedIn && session.userId ? 'user:' + session.userId : guestOwner;
    if (authVerified && draftOwner !== nextOwner) {
      try { saveVisibleDrafts(); } catch (error) { showAlert('error', error.message); return; }
      commentForm.body.value = '';
      commentList.querySelectorAll('.comment-reply').forEach(box => { box.innerHTML = ''; box.classList.add('hidden'); });
    }
    currentSession = session || { loggedIn: false };
    const changed = !authVerified || draftOwner !== nextOwner;
    draftOwner = nextOwner; authVerified = true;
    if (changed) {
      try { const row = draftStore().get(draftOwner); if (row && !commentForm.body.value) commentForm.body.value = row.body; }
      catch (error) { draftStatus.textContent = error.message; }
    }
    paintDrafts();
    const loggedIn = Boolean(currentSession.loggedIn);
    document.documentElement.dataset.discussAuth = loggedIn ? "signed-in" : "signed-out";
    try {
      sessionStorage.setItem(AUTH_CACHE_KEY, JSON.stringify({
        loggedIn,
        isAdmin: loggedIn ? Boolean(currentSession.isAdmin) : false,
        checkedAt: Date.now(),
      }));
    } catch {
      // storage can be unavailable
    }
    if (loggedIn) {
      toolbarAuthBtn.textContent = "Sign out of discussions";
      toolbarAuthBtn.classList.remove("btn-primary");
      toolbarAuthBtn.setAttribute("aria-label", "Sign out of discussion");
      showCommentPanel();
    } else {
      toolbarAuthBtn.textContent = "Sign in with email";
      toolbarAuthBtn.classList.add("btn-primary");
      toolbarAuthBtn.setAttribute("aria-label", "Sign in to discuss");
      commentPanel.classList.remove("hidden");
      hideSignInPanel();
    }
    commentForm.querySelector('button[type="submit"]').textContent = loggedIn ? 'Post comment' : 'Sign in to post';
    preferencePanel.classList.toggle('hidden', !loggedIn);
    moderatorPanel.classList.toggle('hidden', !loggedIn || !currentSession.isAdmin);
    if (changed) {
      document.getElementById('discussion-reports').replaceChildren();
      document.getElementById('discussion-notes').replaceChildren();
      reportOffset = noteOffset = 0;
      preferenceCheckbox.checked = false; preferenceCheckbox.disabled = true;
      if (loggedIn) {
        const owner = draftOwner;
        fetchJson('/api/discuss-auth/preferences').then(data => {
          if (owner !== draftOwner || !currentSession.loggedIn) return;
          preferenceCheckbox.checked = data.replyEmail === true;
          preferenceCheckbox.disabled = false;
          preferenceStatus.textContent = 'Direct replies only. You can disable these emails here or from an email link.';
        }).catch(error => { if (owner === draftOwner) preferenceStatus.textContent = readableError(error); });
      }
    }
  };

  preferenceCheckbox.addEventListener('change', async () => {
    const owner = draftOwner, enabled = preferenceCheckbox.checked;
    preferenceCheckbox.disabled = true;
    try {
      const data = await fetchJson('/api/discuss-auth/preferences', {method:'POST',body:JSON.stringify({replyEmail:enabled})});
      if (owner === draftOwner) { preferenceCheckbox.checked = data.replyEmail; preferenceStatus.textContent = enabled ? 'Reply emails enabled for your account.' : 'Reply emails disabled.'; }
    } catch (error) { if (owner === draftOwner) { preferenceCheckbox.checked = !enabled; preferenceStatus.textContent = readableError(error); } }
    finally { if (owner === draftOwner && currentSession.loggedIn) preferenceCheckbox.disabled = false; }
  });
  reportDialog.querySelector('.report-cancel').onclick = () => reportDialog.close();
  reportDialog.querySelector('form').onsubmit = async event => {
    event.preventDefault();
    const form = event.currentTarget, button = form.querySelector('button[type="submit"]');
    if (button.disabled) return;
    button.disabled = true;
    try {
      await fetchJson(`/api/discussions/${encodeURIComponent(STUDY_SLUG)}/comments/${encodeURIComponent(reportTarget)}/report`,
        {method:'POST',body:JSON.stringify({reason:form.reason.value})});
      reportDialog.close(); form.reset(); showAlert('success','Report received privately. A moderator will review it.');
    } catch (error) { document.getElementById('discussion-report-status').textContent = readableError(error); }
    finally { button.disabled = false; }
  };
  const loadReports = async (append = false) => {
    const owner = draftOwner;
    const button = document.getElementById('discussion-load-reports');
    if (button.disabled) return;
    button.disabled = true;
    try {
      const offset = append ? reportOffset : 0;
      const data = await fetchJson(`/api/discussions/reports?limit=50&offset=${offset}`);
      if (owner !== draftOwner || !currentSession.isAdmin) return;
      const list = document.getElementById('discussion-reports');
      if (!append) list.replaceChildren();
      for (const report of data.reports || []) {
        const item = document.createElement('article');
        const reason = document.createElement('p'); reason.textContent = 'Report: ' + report.reason;
        const body = document.createElement('p'); body.textContent = report.authorName + ': ' + report.body;
        const link = document.createElement('a'); link.href = '../' + encodeURIComponent(report.slug) + '/discussion.html#c-' + encodeURIComponent(report.commentId); link.textContent = 'Open comment';
        const resolve = document.createElement('button'); resolve.type = 'button'; resolve.className = 'btn btn-tiny'; resolve.textContent = 'Resolve report';
        const resolveAction = async () => {
          await fetchJson('/api/discussions/reports/' + encodeURIComponent(report.id) + '/resolve',{method:'POST',body:'{}'});
          item.remove();
          reportOffset = Math.max(0, reportOffset - 1);
        };
        resolve.onclick = async () => { resolve.disabled = true; try { await resolveAction(); } catch (error) { showAlert('error',readableError(error)); resolve.disabled = false; } };
        item.append(reason, body, link, ' ', resolve);
        if (report.status === 'visible') {
          const hide = document.createElement('button'); hide.type = 'button'; hide.className = 'btn btn-tiny'; hide.textContent = 'Hide comment and resolve';
          hide.onclick = async () => {
            if (!confirm('Hide this comment from the public discussion and resolve this report?')) return;
            hide.disabled = true; resolve.disabled = true;
            try {
              await fetchJson(`/api/discussions/${encodeURIComponent(report.slug)}/comments/${encodeURIComponent(report.commentId)}/hide`,{method:'POST',body:JSON.stringify({sourceUpdatedAt:report.sourceUpdatedAt})});
              await resolveAction(); await loadComments();
            } catch (error) { showAlert('error',readableError(error)); hide.disabled = false; resolve.disabled = false; }
          };
          item.append(' ',hide);
        }
        list.append(item);
      }
      reportOffset = offset + (data.reports || []).length;
      document.getElementById('discussion-more-reports').classList.toggle('hidden', !data.meta?.hasMore);
      document.getElementById('discussion-reports-status').textContent = list.children.length ? 'Reports are private. Resolving alone keeps the comment visible.' : 'No open reports.';
    } catch (error) { showAlert('error',readableError(error)); }
    finally { button.disabled = false; }
  };
  document.getElementById('discussion-load-reports').onclick = () => loadReports();
  document.getElementById('discussion-more-reports').onclick = () => loadReports(true);
  const loadNotes = async (append = false) => {
    const owner = draftOwner;
    const button = document.getElementById('discussion-load-notes');
    if (button.disabled) return;
    button.disabled = true;
    try {
      const offset = append ? noteOffset : 0;
      const data = await fetchJson(`/api/discussions/unclear?limit=50&offset=${offset}`);
      if (owner !== draftOwner || !currentSession.isAdmin) return;
      const list = document.getElementById('discussion-notes');
      if (!append) list.replaceChildren();
      const count = document.getElementById('discussion-notes-status');
      let total = data.meta?.total || 0;
      const showCount = () => { count.textContent = total ? `${total} ${total === 1 ? 'note' : 'notes'}, grouped by passage. They are private, and the senders are unknown.` : 'No open notes.'; };
      for (const entry of data.notes || []) {
        const item = document.createElement('article');
        const link = document.createElement('a');
        link.href = entry.page + (entry.headingId ? '#' + encodeURIComponent(entry.headingId) : '');
        link.textContent = entry.page.split('/').pop().replace(/\.html$/, '').replace(/-/g, ' ') + (entry.heading ? ': ' + entry.heading : '');
        const body = document.createElement('p'); body.style.whiteSpace = 'pre-wrap'; body.textContent = entry.note;
        const when = document.createElement('small'); when.textContent = new Date(entry.createdAt).toLocaleDateString();
        const settle = document.createElement('button'); settle.type = 'button'; settle.className = 'btn btn-tiny'; settle.textContent = 'Mark as settled';
        settle.setAttribute('aria-label', 'Mark as settled: ' + link.textContent);
        settle.onclick = async () => {
          settle.disabled = true;
          try {
            await fetchJson('/api/discussions/unclear/' + encodeURIComponent(entry.id) + '/resolve',{method:'POST',body:'{}'});
            item.remove(); noteOffset = Math.max(0, noteOffset - 1); total = Math.max(0, total - 1); showCount();
          } catch (error) { showAlert('error',readableError(error)); settle.disabled = false; }
        };
        item.append(link, body, when, ' ', settle);
        list.append(item);
      }
      noteOffset = offset + (data.notes || []).length;
      document.getElementById('discussion-more-notes').classList.toggle('hidden', !data.meta?.hasMore);
      showCount();
    } catch (error) { showAlert('error',readableError(error)); }
    finally { button.disabled = false; }
  };
  document.getElementById('discussion-load-notes').onclick = () => loadNotes();
  document.getElementById('discussion-more-notes').onclick = () => loadNotes(true);

  const removeComment = async (commentId, action) => {
    const prompt = action === "hide" ? "Hide this comment?" : "Delete this comment?";
    if (!window.confirm(prompt)) return;
    const path = action === "hide"
      ? `/api/discussions/${encodeURIComponent(STUDY_SLUG)}/comments/${encodeURIComponent(commentId)}/hide`
      : `/api/discussions/${encodeURIComponent(STUDY_SLUG)}/comments/${encodeURIComponent(commentId)}/delete`;
    const comment = allComments.find((item) => item.id === commentId);
    if (!comment || !Number.isSafeInteger(Number(comment.updatedAt))) {
      throw new Error("Reload the discussion before changing this comment.");
    }
    await fetchJson(path, {
      method: "POST",
      body: JSON.stringify({sourceUpdatedAt: Number(comment.updatedAt)}),
    });
    showAlert("success", action === "hide" ? "Comment hidden." : "Comment deleted.");
    await loadComments();
  };

  const openReply = (commentId, force = false) => {
    try { saveVisibleDrafts(); } catch (error) { showAlert('error', error.message); return; }
    commentList.querySelectorAll(".comment-reply").forEach((el) => {
      if (el.dataset.replyFor !== commentId) {
        el.classList.add("hidden");
        el.innerHTML = "";
      }
    });
    const box = commentList.querySelector(`.comment-reply[data-reply-for="${CSS.escape(commentId)}"]`);
    if (!box) return;
    if (!force && !box.classList.contains("hidden") && box.innerHTML) {
      box.classList.add("hidden");
      box.innerHTML = "";
      return;
    }
    box.innerHTML = `<form class="reply-form">
        <textarea name="body" maxlength="8192" required placeholder="Write a reply&hellip;"></textarea>
        <div class="compose-actions">
          <button type="submit" class="btn btn-primary btn-tiny">Post reply</button>
          <button type="button" class="btn btn-tiny reply-cancel">Cancel</button>
        </div>
      </form>`;
    box.classList.remove("hidden");
    const ta = box.querySelector("textarea");
    try { const row = draftStore().get(draftOwner, commentId); if (row && ta) ta.value = row.body; } catch (error) { showAlert('error', error.message); }
    if (ta) ta.focus();
  };

  commentList.addEventListener("click", async (event) => {
    const report = event.target.closest('[data-action="report"]');
    if (report) {
      reportTarget = report.dataset.commentId;
      document.getElementById('discussion-report-status').textContent = '';
      reportDialog.showModal(); reportDialog.querySelector('textarea').focus(); return;
    }
    const cancel = event.target.closest(".reply-cancel");
    if (cancel) {
      try { saveVisibleDrafts(); } catch (error) { showAlert('error', error.message); return; }
      const box = cancel.closest(".comment-reply");
      if (box) {
        box.classList.add("hidden");
        box.innerHTML = "";
      }
      return;
    }
    const button = event.target.closest(".comment-action");
    if (!button) return;
    const commentId = button.dataset.commentId;
    const action = button.dataset.action;
    if (!commentId || !action) return;
    if (action === "reply") {
      openReply(commentId);
      return;
    }
    button.disabled = true;
    try {
      await removeComment(commentId, action);
    } catch (err) {
      showAlert("error", readableError(err));
      button.disabled = false;
    }
  });

  const postComment = async (body, parentId) => {
    const verified = await fetchJson('/api/discuss-auth/me');
    if (!verified.loggedIn || 'user:' + verified.userId !== draftOwner) {
      setAuthUi(verified);
      throw new Error('Discussion sign-in changed. Your draft stays with its original account. Sign in to that account to continue.');
    }
    return fetchJson(`/api/discussions/${encodeURIComponent(STUDY_SLUG)}/comments`, {
      method: "POST",
      body: JSON.stringify({ body, title: STUDY_TITLE, parentId: parentId || null }),
    });
  };

  commentList.addEventListener("submit", async (event) => {
    const form = event.target.closest(".reply-form");
    if (!form) return;
    event.preventDefault();
    const box = form.closest(".comment-reply");
    const parentId = box ? box.dataset.replyFor : null;
    const body = form.body.value.trim();
    if (!body) {
      showAlert("error", "Reply cannot be empty.");
      return;
    }
    const submitBtn = form.querySelector('button[type="submit"]');
    if (submitBtn?.disabled) return;
    if (submitBtn) submitBtn.disabled = true;
    form.body.readOnly = true;
    try {
      saveDraft(parentId, form.body.value);
      if (!currentSession.loggedIn) { showSignInPanel(); return; }
      await postComment(body, parentId);
      form.body.value = '';
      try { draftStore().put(draftOwner, parentId, ''); } catch (_) { /* Keep a newer draft written in another tab. */ }
      showAlert("success", "Reply posted.");
      await loadComments();
    } catch (err) {
      showAlert("error", readableError(err));
    } finally {
      if (submitBtn) submitBtn.disabled = false;
      form.body.readOnly = false;
    }
  });

  const loadComments = async ({ append = false } = {}) => {
    try { saveVisibleDrafts(); } catch (error) { showAlert('error', error.message); return; }
    if (!append) {
      nextOffset = 0;
      allComments = [];
      showCommentsLoading();
    } else if (loadMoreBtn) {
      loadMoreBtn.disabled = true;
    }
    try {
      const data = await fetchJson(
        `/api/discussions/${encodeURIComponent(STUDY_SLUG)}?limit=${PAGE_SIZE}&offset=${nextOffset}`,
      );
      if (data.viewer && typeof data.viewer.loggedIn === "boolean") {
        setAuthUi(data.viewer);
      } else {
        // Keep the page compatible while an older Worker deployment is still
        // serving the comments response during rollout.
        try {
          setAuthUi(await fetchJson("/api/discuss-auth/me"));
        } catch {
          setAuthUi({ loggedIn: false });
        }
      }
      const batch = data.comments || [];
      if (initialLastSeen === null) initialLastSeen = lastSeenForSlug();
      allComments = append ? allComments.concat(batch) : batch;
      nextOffset += batch.length;
      hasMore = typeof data.meta?.hasMore === "boolean" ? data.meta.hasMore : batch.length === PAGE_SIZE;
      renderComments();
      markDiscussionSeen(allComments);
      if (commentsError) commentsError.classList.add("hidden");
    } catch (err) {
      if (commentList && !append) {
        commentList.innerHTML = "";
        commentList.removeAttribute("aria-busy");
      }
      if (commentsEmpty) commentsEmpty.classList.add("hidden");
      if (commentsError) commentsError.classList.remove("hidden");
      throw err;
    } finally {
      if (loadMoreBtn) loadMoreBtn.disabled = false;
    }
  };

  if (commentsRetry) {
    commentsRetry.addEventListener("click", () => {
      loadComments().catch((err) => showAlert("error", readableError(err)));
    });
  }

  if (loadMoreBtn) {
    loadMoreBtn.addEventListener("click", () => {
      loadComments({ append: true }).catch((err) => showAlert("error", readableError(err)));
    });
  }

  const savedName = (() => {
    try {
      return localStorage.getItem(DISPLAY_NAME_KEY) || "";
    } catch {
      return "";
    }
  })();
  if (savedName) {
    const nameInput = magicForm.querySelector('input[name="displayName"]');
    if (nameInput) nameInput.value = savedName;
  }

  magicForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    const form = event.currentTarget;
    const email = form.email.value.trim();
    const displayName = form.displayName.value.trim();
    const turnstileTokenValue = turnstileToken();
    if (!turnstileTokenValue) {
      scheduleSignInTurnstile();
      showAlert("error", "Complete the verification check below.");
      return;
    }
    try {
      saveVisibleDrafts();
      const returnUrl = new URL(location.href);
      returnUrl.searchParams.delete('discuss_error');
      returnUrl.searchParams.set('discuss_draft', guestId);
      const data = await fetchJson("/api/discuss-auth/magic-link", {
        method: "POST",
        body: JSON.stringify({
          email,
          displayName,
          turnstileToken: turnstileTokenValue,
          returnTo: returnUrl.href,
        }),
      });
      try {
        localStorage.setItem(DISPLAY_NAME_KEY, displayName);
      } catch {
        // ignore storage errors
      }
      showAlert("success", data.message || "Check your email for a sign-in link.");
      paintDrafts();
      resetSignInTurnstile();
    } catch (err) {
      showAlert("error", readableError(err));
      resetSignInTurnstile();
    }
  });

  commentForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    const form = event.currentTarget;
    const body = form.body.value.trim();
    if (!body) {
      showAlert("error", "Comment cannot be empty.");
      return;
    }
    const button = form.querySelector('button[type="submit"]');
    if (button.disabled) return;
    button.disabled = true;
    form.body.readOnly = true;
    try {
      saveDraft();
      if (!currentSession.loggedIn) { showSignInPanel(); return; }
      await postComment(body, null);
      form.body.value = "";
      try { draftStore().put(draftOwner, '', ''); } catch (_) { /* Keep a newer draft written in another tab. */ }
      showAlert("success", "Comment posted.");
      await loadComments();
      const textarea = form.querySelector('textarea[name="body"]');
      if (textarea) textarea.focus();
    } catch (err) {
      showAlert("error", readableError(err));
    } finally {
      button.disabled = false;
      form.body.readOnly = false;
    }
  });

  addEventListener('pageshow', event => { if (event.persisted) loadComments().catch(error => showAlert('error', readableError(error))); });
  document.addEventListener('visibilitychange', () => { if (!document.hidden && authVerified) loadComments().catch(error => showAlert('error', readableError(error))); });
  loadComments().catch((err) => showAlert("error", readableError(err)));
})();
"""
DISCUSS_JS = DISCUSS_JS.replace(
    "(() => {\n  const cfg = window.AMD_DISCUSS || {};",
    "(() => {\n  const COMMENTS_LOADING_HTML = "
    + json.dumps(comments_loading_html())
    + ";\n  const cfg = window.AMD_DISCUSS || {};",
    1,
)


def render_discussion_page(row: StudyRow) -> str:
    title = display_title(row)
    links = _relative_links(row)
    status_note = ""
    if row.status == StudyStatus.DRAFT:
        status_note = ' <span class="status-badge status-badge--draft">Draft</span>'
    elif row.status == StudyStatus.ONGOING:
        status_note = ' <span class="status-badge status-badge--planned">Planned</span>'
    feedback = feedback_href(title)
    paper_links = _toolbar_paper_links(links)
    header_note = _discussion_header_note(row, feedback)
    if row.status == StudyStatus.ONGOING and has_approved_proposal_stub(row.slug):
        planned_callout = _approved_proposal_callout(row, links)
    elif row.status == StudyStatus.ONGOING:
        planned_callout = _planned_study_callout(row)
    else:
        planned_callout = ""

    assets = links["assets"]
    studies_prefix = "../../Studies/" if row.table == StudyTable.APPLIED else "../"
    home_nav = site_home_and_tools(
        home_href=links["catalog"], studies_prefix=studies_prefix
    )
    css_href = html.escape(f"{assets}/{DISCUSS_CSS_NAME}?v={ASSET_VERSION}")
    js_href = html.escape(f"{assets}/{DISCUSS_JS_NAME}?v={ASSET_VERSION}")
    canonical = _canonical_url(row)
    card_url = _social_card_url(row.slug)
    description = f"Reader discussion for the study \u201c{title}\u201d on AnalyticMadhyasthDarshan.org."

    config_json = json.dumps(
        {
            "slug": row.slug,
            "title": title,
            "siteHost": site_base_url().replace("https://", "").replace("http://", "").rstrip("/"),
            "apiFallback": DISCUSSIONS_API_FALLBACK,
            "turnstileSiteKey": TURNSTILE_SITE_KEY,
            "turnstileAction": TURNSTILE_ACTION,
        },
        ensure_ascii=False,
    )
    ld_json = json.dumps(
        {
            "@context": "https://schema.org",
            "@type": "DiscussionForumPosting",
            "headline": f"Discussion: {title}",
            "url": canonical,
            "about": title,
            "isPartOf": {
                "@type": "WebSite",
                "name": "AnalyticMadhyasthDarshan.org",
                "url": site_base_url().rstrip("/") + "/",
            },
        },
        ensure_ascii=False,
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>Discussion &mdash; {html.escape(title)}</title>
<meta name="description" content="{html.escape(description)}">
<link rel="canonical" href="{html.escape(canonical)}">
{favicon_link_tags()}
{site_feed_link_tags()}
<meta property="og:type" content="website">
<meta property="og:site_name" content="AnalyticMadhyasthDarshan.org">
<meta property="og:title" content="Discussion &mdash; {html.escape(title)}">
<meta property="og:description" content="{html.escape(description)}">
<meta property="og:url" content="{html.escape(canonical)}">
<meta property="og:image" content="{html.escape(card_url)}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{html.escape(title)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Discussion &mdash; {html.escape(title)}">
<meta name="twitter:description" content="{html.escape(description)}">
<meta name="twitter:image" content="{html.escape(card_url)}">
<script type="application/ld+json">
{ld_json}
</script>
{THEME_BOOTSTRAP_SCRIPT}
{AUTH_BOOTSTRAP_SCRIPT}
<link rel="stylesheet" href="{css_href}">
</head>
<body>
<div class="wrap">
  <header class="discuss-header">
    <nav class="discuss-toolbar" aria-label="Discussion navigation">
      <div class="discuss-toolbar-row">
        <div class="discuss-toolbar-home">{home_nav}</div>
        <h1 class="discuss-toolbar-title">{html.escape(title)}{status_note}</h1>
        <span class="discuss-toolbar-actions">
{paper_links}          <a class="discuss-toolbar-link discuss-toolbar-feedback" href="{html.escape(feedback)}" rel="noopener">Suggest a correction</a>
          <button type="button" id="toolbar-auth-btn" class="btn btn-sm btn-auth btn-primary">Sign in with email</button>
        </span>
      </div>
    </nav>
    {header_note}
  </header>

  <div id="discuss-alert" class="alert hidden" role="status"></div>
  <section id="discussion-preferences" class="action-panel hidden" aria-label="Discussion email preferences">
    <label><input id="discussion-reply-email" type="checkbox" disabled> Email me when someone replies to my comments</label>
    <p id="discussion-preference-status" role="status">Loading your preference…</p>
  </section>
  <section id="discussion-moderation" class="action-panel hidden" aria-labelledby="discussion-moderation-heading">
    <h2 id="discussion-moderation-heading">Private moderator reports</h2>
    <button id="discussion-load-reports" type="button" class="btn btn-sm">Load reports</button>
    <p id="discussion-reports-status" role="status"></p>
    <div id="discussion-reports"></div>
    <button id="discussion-more-reports" type="button" class="btn btn-sm hidden">Load more reports</button>
    <h2>Passages readers found unclear</h2>
    <button id="discussion-load-notes" type="button" class="btn btn-sm">Load notes from all studies</button>
    <p id="discussion-notes-status" role="status"></p>
    <div id="discussion-notes"></div>
    <button id="discussion-more-notes" type="button" class="btn btn-sm hidden">Load more notes</button>
  </section>
  <dialog id="discussion-report-dialog" aria-labelledby="discussion-report-heading" style="max-width:min(560px,90vw)">
    <h2 id="discussion-report-heading">Report a comment</h2>
    <p>Your report is private. Reporting does not automatically hide the comment.</p>
    <form>
      <label>Reason<textarea name="reason" required maxlength="1000" rows="4" style="width:100%;box-sizing:border-box"></textarea></label>
      <p id="discussion-report-status" role="status"></p>
      <button type="submit" class="btn btn-primary">Send report</button>
      <button type="button" class="btn report-cancel">Cancel</button>
    </form>
  </dialog>
{planned_callout}
  <section id="sign-in-panel" class="action-panel hidden" aria-labelledby="sign-in-heading">
    <h2 id="sign-in-heading">Sign in with email to comment</h2>
    <p class="auth-sign-in-note">Discussions use email sign-in. Proposals, submissions and corrections use GitHub. Open the email link in this browser, then confirm. Links expire after 15 minutes; you can request another here. Your saved text is kept and is never posted automatically. Display names are set when an account is first created.</p>
    <form id="magic-link-form" class="auth-row">
      <div class="auth-grid">
        <label>Email<input type="email" name="email" autocomplete="email" required></label>
        <label>Display name<input type="text" name="displayName" maxlength="80" autocomplete="nickname" required></label>
      </div>
      <div class="turnstile-wrap">
        <div id="sign-in-turnstile" class="cf-turnstile" data-sitekey="{TURNSTILE_SITE_KEY}" data-action="{TURNSTILE_ACTION}"></div>
      </div>
      <div class="compose-actions">
        <button type="submit" class="btn btn-primary">Email me a sign-in link</button>
      </div>
    </form>
  </section>

  <section id="comment-panel" class="action-panel hidden" aria-labelledby="comment-heading">
    <h2 id="comment-heading">Add a comment</h2>
    <form id="comment-form" class="auth-row">
      <label>Your comment<textarea name="body" maxlength="8192" required placeholder="Share a question or comment&hellip;"></textarea></label>
      <div class="compose-actions">
        <button type="submit" class="btn btn-primary">Post comment</button>
      </div>
    </form>
    <p id="discussion-draft-status" role="status">Text saves in this browser. Use the same browser to recover it after sign-in.</p>
    <div id="discussion-draft-list"></div>
    <button type="button" id="discussion-download-draft" class="btn btn-tiny">Download current text</button>
  </section>

  <section class="comments-section" aria-labelledby="comments-heading">
    <h2 id="comments-heading">Comments</h2>
    <ul id="comment-list" class="comments" aria-live="polite" aria-busy="true">
      {comments_loading_html()}
    </ul>
    <p id="comments-empty" class="hidden">No comments yet. Be the first to start the discussion.</p>
    <p id="comments-error" class="comments-error hidden">
      Comments could not be loaded.
      <button type="button" id="comments-retry" class="comments-retry">Try again</button>
    </p>
    <div id="load-more-wrap" class="comments-list-actions hidden">
      <button type="button" id="load-more" class="btn">Load more comments</button>
    </div>
  </section>
</div>

<script>window.AMD_DISCUSS = {config_json};</script>
{AUTH_RENDER_BOOTSTRAP_SCRIPT}
<script src="{assets}/discussion-drafts.js?v={ASSET_VERSION}"></script>
<script src="{js_href}"></script>
</body>
</html>
"""


def write_shared_assets() -> list[Path]:
    target = assets_dir()
    target.mkdir(parents=True, exist_ok=True)
    css_path = target / DISCUSS_CSS_NAME
    js_path = target / DISCUSS_JS_NAME
    write_text_lf(css_path, DISCUSS_CSS)
    write_text_lf(js_path, DISCUSS_JS)
    return [css_path, js_path]


def write_discussion_page(row: StudyRow) -> Path | None:
    if row.status == StudyStatus.ONGOING:
        remove_discussion_page(row)
        return None
    path = discussion_output_path(row)
    if path is None:
        return None
    path.parent.mkdir(parents=True, exist_ok=True)
    write_text_lf(path, render_discussion_page(row))
    return path


def remove_discussion_page(row: StudyRow) -> None:
    path = discussion_output_path(row)
    if path and path.is_file():
        path.unlink()


def build_discussion_pages_for_rows(rows: list[StudyRow]) -> list[Path]:
    written: list[Path] = []
    for row in rows:
        path = write_discussion_page(row)
        if path:
            written.append(path)
    return written


def build_all_discussion_pages() -> list[Path]:
    write_shared_assets()
    written: list[Path] = []
    for table in CATALOG_TABLES:
        written.extend(build_discussion_pages_for_rows(load_catalog_rows(table)))
    return written


def verify_discussion_pages() -> list[str]:
    errors: list[str] = []
    css_path = assets_dir() / DISCUSS_CSS_NAME
    js_path = assets_dir() / DISCUSS_JS_NAME
    if not css_path.is_file():
        errors.append(f"Missing shared discussion stylesheet: {css_path.relative_to(STUDIES.parent)}")
    elif css_path.read_text(encoding="utf-8") != DISCUSS_CSS:
        errors.append(f"Stale shared discussion stylesheet: {css_path.relative_to(STUDIES.parent)}")
    if not js_path.is_file():
        errors.append(f"Missing shared discussion script: {js_path.relative_to(STUDIES.parent)}")
    elif js_path.read_text(encoding="utf-8") != DISCUSS_JS:
        errors.append(f"Stale shared discussion script: {js_path.relative_to(STUDIES.parent)}")
    if 'script.dataset.discussTurnstile = "true"' not in DISCUSS_JS:
        errors.append("Discussion Turnstile must be loaded on demand from the shared script")
    if "const loadSession" in DISCUSS_JS:
        errors.append("Discussion comments must not wait on a separate session request")
    for table in CATALOG_TABLES:
        for row in load_catalog_rows(table):
            if row.status == StudyStatus.ONGOING:
                continue
            path = discussion_output_path(row)
            if path is None:
                continue
            if not path.is_file():
                errors.append(f"Missing discussion page for {row.slug}: {path.relative_to(STUDIES.parent)}")
                continue
            actual = path.read_text(encoding="utf-8")
            expected = render_discussion_page(row)
            if actual != expected:
                errors.append(f"Stale discussion page for {row.slug}: {path.relative_to(STUDIES.parent)}")
            if '<script src="https://challenges.cloudflare.com' in actual:
                errors.append(f"Discussion page loads Turnstile before login: {path.relative_to(STUDIES.parent)}")
            if 'class="comments-loading"' not in actual or 'aria-busy="true"' not in actual:
                errors.append(f"Discussion page lacks its initial loading state: {path.relative_to(STUDIES.parent)}")
    return errors


def main() -> int:
    written = build_all_discussion_pages()
    print(f"Wrote shared discussion assets to {assets_dir().relative_to(STUDIES.parent)}.")
    print(f"Wrote {len(written)} discussion page(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
