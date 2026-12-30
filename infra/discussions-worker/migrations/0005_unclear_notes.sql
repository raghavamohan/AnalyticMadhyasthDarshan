-- Private notes about passages readers found unclear. No sign-in is needed, and
-- no name, email, account or network address is stored with a note.
CREATE TABLE IF NOT EXISTS unclear_notes (
  id TEXT PRIMARY KEY,
  page TEXT NOT NULL,
  heading_id TEXT NOT NULL DEFAULT '',
  heading TEXT NOT NULL DEFAULT '',
  body TEXT NOT NULL,
  state TEXT NOT NULL DEFAULT 'open' CHECK (state IN ('open', 'resolved')),
  created_at INTEGER NOT NULL,
  resolved_at INTEGER
);
CREATE INDEX IF NOT EXISTS unclear_notes_open ON unclear_notes(state, page, heading_id, created_at);
CREATE INDEX IF NOT EXISTS unclear_notes_created ON unclear_notes(created_at);
