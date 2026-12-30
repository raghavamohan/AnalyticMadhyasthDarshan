"""Checks for the pinned deck renderer: its addresses, and the script that downloads it."""
from __future__ import annotations

import contextlib
import hashlib
import json
import re
import shutil
import subprocess
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent


class PinnedInstallerTests(unittest.TestCase):
    def test_production_installer_is_pinned_and_has_a_lasting_address(self) -> None:
        manifest = json.loads((SCRIPTS / "presentation-pipeline.json").read_text(encoding="utf-8"))
        renderer = manifest["rendererProfiles"][manifest["productionProfile"]]
        installer, version = renderer["installer"], renderer["version"]
        self.assertRegex(installer["sha256"], r"\A[0-9a-f]{64}\Z")
        self.assertRegex(installer["url"], r"\Ahttps://download(archive)?\.documentfoundation\.org/libreoffice/")
        self.assertIn(re.match(r"\d+\.\d+\.\d+", version)[0], installer["url"])
        # Mirrors drop a release when the next one appears; the archive keeps it.
        self.assertTrue(installer["archiveUrl"].startswith(
            f"https://downloadarchive.documentfoundation.org/libreoffice/old/{version}/"))


@unittest.skipUnless(shutil.which("pwsh") or shutil.which("powershell"), "PowerShell is not installed")
class InstallerDownloadTests(unittest.TestCase):
    """Run the real script against a local server, without installing anything."""

    GOOD = b"pinned installer"

    @contextlib.contextmanager
    def server(self, answers: dict[str, list]):
        asked: list[str] = []

        class Handler(BaseHTTPRequestHandler):
            def do_GET(self) -> None:
                asked.append(self.path)
                queue = answers[self.path]
                answer = queue.pop(0) if len(queue) > 1 else queue[0]
                body = answer if isinstance(answer, bytes) else b"error"
                self.send_response(200 if isinstance(answer, bytes) else answer)
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, *_args) -> None:
                pass

        http = HTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=http.serve_forever, daemon=True).start()
        try:
            yield f"http://127.0.0.1:{http.server_port}", asked
        finally:
            http.shutdown()
            http.server_close()

    def fetch(self, answers: dict[str, list], *, saved: bytes | None = None):
        with tempfile.TemporaryDirectory() as temp, self.server(answers) as (base, asked):
            root = Path(temp)
            script = Path(__file__).with_name("_install_presentation_renderer.ps1")
            shutil.copy(script, root / script.name)
            (root / "presentation-pipeline.json").write_text(json.dumps({"rendererProfiles": {"libreoffice-production": {
                "engine": "libreoffice", "version": "1.2.3.4", "installer": {
                    "url": base + "/mirror", "archiveUrl": base + "/archive", "sha256": hashlib.sha256(self.GOOD).hexdigest()}}}}))
            installer = root / "cache" / "LibreOffice-1.2.3.4-x86_64.msi"
            if saved is not None:
                installer.parent.mkdir()
                installer.write_bytes(saved)
            shell = shutil.which("pwsh") or shutil.which("powershell")
            done = subprocess.run([shell, "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(root / script.name),
                                   "-CacheDirectory", str(installer.parent), "-DownloadOnly"],
                                  capture_output=True, text=True, timeout=60)
            kept = installer.read_bytes() if installer.is_file() else None
            left = [path.name for path in installer.parent.iterdir() if path != installer]
            return done.returncode, kept, asked, left, done.stdout + done.stderr

    def test_installer_comes_from_any_address_with_the_right_checksum(self) -> None:
        good, bad = self.GOOD, b"something else"
        for name, answers, saved, asked in (
            ("first address works", {"/mirror": [good], "/archive": [500]}, None, ["/mirror"]),
            ("first address is down", {"/mirror": [404], "/archive": [good]}, None, ["/mirror", "/archive"]),
            ("first address serves another file", {"/mirror": [bad], "/archive": [good]}, None, ["/mirror", "/archive"]),
            ("a second try works", {"/mirror": [503, good], "/archive": [500]}, None, ["/mirror", "/archive", "/mirror"]),
            ("a saved copy needs no server", {"/mirror": [500], "/archive": [500]}, good, []),
            ("a damaged copy is replaced", {"/mirror": [good], "/archive": [500]}, bad, ["/mirror"]),
        ):
            with self.subTest(name):
                code, kept, requests, left, output = self.fetch(answers, saved=saved)
                self.assertEqual((code, kept, requests, left), (0, good, asked, []), output)

    def test_no_address_with_the_right_file_fails_and_keeps_nothing(self) -> None:
        code, kept, requests, left, output = self.fetch({"/mirror": [b"something else"], "/archive": [500]})
        self.assertNotEqual(code, 0)
        self.assertEqual((kept, left), (None, []))
        self.assertEqual(requests, ["/mirror", "/archive"] * 2)
        self.assertIn("No address served the pinned LibreOffice installer", output)


if __name__ == "__main__":
    unittest.main()
