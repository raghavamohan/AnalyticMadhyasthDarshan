"""Security regressions, including the actual atomic SQL on two connections."""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from pathlib import Path
import re
import sqlite3
import subprocess
import tempfile
import unittest

from _common import BASE


class PortalSecurityTests(unittest.TestCase):
    def test_javascript_security_contracts(self):
        result = subprocess.run(["node", str(BASE / "Scripts/_test_portal_security.mjs")], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_no_workflow_uses_the_trigger_github_blocks(self):
        # In a public repository GitHub fails such a run at startup by default, and
        # nothing but the run's own web page says why.
        for path in sorted((BASE / ".github/workflows").glob("*.yml")):
            lines = path.read_text(encoding="utf-8").splitlines()
            code = "\n".join(line for line in lines if not line.lstrip().startswith("#"))
            self.assertNotIn("pull_request_target", code, path.name)

    def test_magic_link_consumption_is_atomic_and_checks_expiry(self):
        source = (BASE / "infra/discussions-worker/src/db.js").read_text(encoding="utf-8")
        sql = re.search(r"UPDATE magic_tokens SET used_at = \?[\s\S]*?RETURNING email, display_name, return_to", source)[0]
        with tempfile.TemporaryDirectory() as directory:
            database = str(Path(directory) / "tokens.sqlite")
            with closing(sqlite3.connect(database)) as connection, connection:
                connection.executescript((BASE / "infra/discussions-worker/migrations/0001_init.sql").read_text(encoding="utf-8"))
                connection.executescript((BASE / "infra/discussions-worker/migrations/0002_sessions.sql").read_text(encoding="utf-8"))
                connection.executescript((BASE / "infra/discussions-worker/migrations/0003_magic_return.sql").read_text(encoding="utf-8"))
                connection.executemany("INSERT INTO magic_tokens (token,email,display_name,expires_at,return_to) VALUES (?, 'test@example.org', 'Test', ?, '/Studies/Test/discussion.html')", [("valid", 200), ("expired", 100)])
                connection.execute("INSERT INTO magic_tokens (token,email,display_name,expires_at) VALUES ('legacy','test@example.org','Test',200)")

            def consume(token):
                with closing(sqlite3.connect(database, timeout=5)) as connection, connection:
                    return connection.execute(sql, (100, token, 100)).fetchone()

            with ThreadPoolExecutor(max_workers=2) as pool:
                results = list(pool.map(consume, ["valid", "valid"]))
            self.assertEqual(sum(result is not None for result in results), 1)
            self.assertIsNone(consume("expired"))
            self.assertIsNone(consume("missing"))
            self.assertIsNone(consume("legacy"))


if __name__ == "__main__":
    unittest.main()
