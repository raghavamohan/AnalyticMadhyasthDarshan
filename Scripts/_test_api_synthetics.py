"""Regression checks for dependency-free production monitoring and failure reports."""
from __future__ import annotations

import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

import _api_synthetics as synthetics


class SyntheticTests(unittest.TestCase):
    def test_startup_without_site_packages_from_another_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            result = subprocess.run(
                [sys.executable, "-S", str(Path(synthetics.__file__).resolve()), "--help"],
                cwd=directory, capture_output=True, text=True, timeout=30,
            )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("--json-out", result.stdout)

    def test_network_failures_produce_complete_report_and_nonzero_exit(self):
        with tempfile.TemporaryDirectory() as directory:
            report_path = Path(directory) / "reports" / "synthetics.json"
            with patch.object(synthetics, "request", side_effect=OSError("network unavailable")):
                with contextlib.redirect_stdout(io.StringIO()) as output:
                    result = synthetics.main(["--json-out", str(report_path)])
            report = json.loads(report_path.read_text(encoding="utf-8"))
        self.assertEqual(result, 1)
        self.assertFalse(report["success"])
        self.assertEqual(len(report["checks"]), 13)
        self.assertTrue(all(not check["ok"] for check in report["checks"]))
        self.assertTrue(all(check["detail"] == "network unavailable" for check in report["checks"]))
        self.assertEqual(json.loads(output.getvalue()), report)

    def test_mcp_http_success_with_tool_error_fails(self):
        for payload in ({"error": {"message": "failed"}}, {"result": {"isError": True}},
                        {"result": {"structuredContent": {"studies": []}}}):
            with self.subTest(payload=payload), patch.object(
                synthetics, "expect_json", return_value=(payload, "request-id", 1)
            ):
                self.assertFalse(synthetics.run_check("mcp", synthetics.mcp_search).ok)

    def test_empty_discussion_database_is_healthy(self):
        with patch.object(synthetics, "expect_json", return_value=(
            {"threads": [], "meta": {"total": 0}}, "request-id", 1
        )):
            self.assertTrue(synthetics.run_check("db", synthetics.discussion_read).ok)

    def test_invalid_discussion_result_fails(self):
        with patch.object(synthetics, "expect_json", return_value=({}, "request-id", 1)):
            self.assertFalse(synthetics.run_check("db", synthetics.discussion_read).ok)

    def test_documents_may_lag_only_while_a_release_can_be_running(self):
        def served(changed=(), status=200):
            def request(url, **_):
                path = url.removeprefix(synthetics.SITE + "/")
                body = b"{}" if path in changed else (synthetics.BASE / path).read_bytes()
                return status, {}, body, 1
            return request
        old = served(["openapi/discussions.json"])
        limit = synthetics.RELEASE_MINUTES
        for name, request, age, ok, detail in [
            ("same files, old commit", served(), 9999, True, "4 canonical documents"),
            ("just merged", old, 1, True, "release in progress: openapi/discussions.json"),
            ("release overdue", old, limit, False, "openapi/discussions.json differs"),
            ("site stuck", old, 9999, False, "openapi/discussions.json differs"),
            ("commit age unknown", old, None, False, "openapi/discussions.json differs"),
            ("commit dated in the future", old, -9999, False, "openapi/discussions.json differs"),
            ("page missing during a release", served(status=404), 1, False, "returned HTTP 404"),
        ]:
            with self.subTest(name), patch.object(synthetics, "request", side_effect=request), \
                 patch.object(synthetics, "minutes_since_commit", return_value=age):
                result = synthetics.run_check("discovery", synthetics.discovery_equality)
                self.assertEqual(result.ok, ok, result.detail)
                self.assertIn(detail, result.detail)

    def test_commit_age_is_read_from_git_and_unknown_outside_a_repository(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            with patch.object(synthetics, "BASE", root), patch.dict("os.environ", {"GIT_CEILING_DIRECTORIES": str(root.parent)}):
                self.assertIsNone(synthetics.minutes_since_commit())
                when = f"{int(time.time()) - 600} +0000"
                run = lambda *args: subprocess.run(["git", *args], cwd=root, check=True, capture_output=True,
                                                   env={**os.environ, "GIT_COMMITTER_DATE": when, "GIT_AUTHOR_DATE": when})
                run("init", "-q")
                run("-c", "user.name=Test", "-c", "user.email=test@example.test", "commit", "-q", "--allow-empty", "-m", "Test")
                self.assertAlmostEqual(synthetics.minutes_since_commit(), 10, delta=1)


if __name__ == "__main__":
    unittest.main()
