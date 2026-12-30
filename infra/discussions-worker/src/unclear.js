// Notes about passages readers found unclear. Anyone can send one without
// signing in; only moderators can read them. Nothing about the sender is stored.
export const MAX_NOTE_LENGTH = 1000;
export const MAX_HEADING_LENGTH = 200;
export const MAX_NOTES_PER_HOUR = 60;
export const MAX_NOTES_STORED = 5000;
const HOUR = 3600000, DAY = 86400000;
export const NOTE_KEEP_MS = 365 * DAY;
export const RESOLVED_KEEP_MS = 90 * DAY;
const PAGE_RE = /^\/(?:Studies|Applications)\/[A-Za-z0-9][A-Za-z0-9-]*\/[A-Za-z0-9][A-Za-z0-9._-]*\.html$/;

function invalid(message) {
  return Object.assign(new Error(message), {status:400});
}
function shortText(value, name) {
  if (value === undefined || value === null) return '';
  if (typeof value !== 'string' || value.length > MAX_HEADING_LENGTH) throw invalid(`${name} must be text of at most ${MAX_HEADING_LENGTH} characters.`);
  return value.replace(/\s+/g, ' ').trim();
}
export function readUnclearNote(data) {
  const page = data?.page;
  if (typeof page !== 'string' || page.length > MAX_HEADING_LENGTH || !PAGE_RE.test(page)) throw invalid('page must be the address of a study page.');
  if (typeof data.note !== 'string') throw invalid('Say what was unclear.');
  const note = data.note.replace(/\r\n/g, '\n').trim();
  if (!note || note.length > MAX_NOTE_LENGTH) throw invalid(`Say what was unclear in 1–${MAX_NOTE_LENGTH} characters.`);
  return {page, headingId:shortText(data.headingId, 'headingId'), heading:shortText(data.heading, 'heading'), note};
}
// Senders are unknown, so the limits cover the whole site: they bound what a
// flood of automated notes could store.
export async function saveUnclearNote(db, {page, headingId, heading, note}, now = Date.now()) {
  const result = await db.prepare(`INSERT INTO unclear_notes (id, page, heading_id, heading, body, created_at)
    SELECT ?, ?, ?, ?, ?, ? WHERE (SELECT COUNT(*) FROM unclear_notes WHERE created_at > ?) < ?
    AND (SELECT COUNT(*) FROM unclear_notes) < ?`)
    .bind(crypto.randomUUID(),page,headingId,heading,note,now,now-HOUR,MAX_NOTES_PER_HOUR,MAX_NOTES_STORED).run();
  return result.meta?.changes === 1;
}
// Notes on one passage are listed together, so repeated trouble shows.
export async function listUnclearNotes(db, limit = 50, offset = 0) {
  const {results} = await db.prepare(`SELECT id, page, heading_id AS headingId, heading, body AS note, created_at AS createdAt
    FROM unclear_notes WHERE state = 'open' ORDER BY page, heading_id, created_at, id LIMIT ? OFFSET ?`).bind(limit,offset).all();
  const count = await db.prepare("SELECT COUNT(*) AS count FROM unclear_notes WHERE state = 'open'").first();
  return {notes:results || [],total:Number(count?.count || 0)};
}
export async function resolveUnclearNote(db, noteId, now = Date.now()) {
  const result = await db.prepare("UPDATE unclear_notes SET state = 'resolved', resolved_at = ? WHERE id = ? AND state = 'open'").bind(now,noteId).run();
  return result.meta?.changes === 1;
}
export async function deleteOldUnclearNotes(env, now = Date.now()) {
  if (!env.DB) return;
  await env.DB.prepare('DELETE FROM unclear_notes WHERE created_at < ?').bind(now-NOTE_KEEP_MS).run();
  await env.DB.prepare("DELETE FROM unclear_notes WHERE state = 'resolved' AND resolved_at < ?").bind(now-RESOLVED_KEEP_MS).run();
}
