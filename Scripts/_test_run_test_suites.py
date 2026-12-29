"""The suite runner must report every failure and keep each suite's output whole."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parent

# Runs the real main() over a directory of stand-in suites.
DRIVER = """
import sys
from pathlib import Path
sys.path.insert(0, sys.argv.pop(1))
import _run_test_suites as runner
runner.SCRIPTS = runner.BASE = Path(sys.argv.pop(1))
runner.HELD = {'_test_held.py': 'held for this test'}
raise SystemExit(runner.main())
"""

# Passes only when the other suite is running at the same moment.
MEET = """
import pathlib, sys, time
here = pathlib.Path(__file__).parent
(here / {mine!r}).touch()
end = time.monotonic() + {patience}
while time.monotonic() < end:
    if (here / {other!r}).exists():
        sys.exit(0)
    time.sleep(0.02)
sys.exit('the other suite never started')
"""


class RunnerTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.suite('held', "raise SystemExit('a held suite must not run')")

    def suite(self, name, body):
        (self.root / f'_test_{name}.py').write_text(body, encoding='utf-8')

    def run_suites(self, *options):
        result = subprocess.run([sys.executable, '-c', DRIVER, str(SCRIPTS), str(self.root), *options],
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=60)
        return result.returncode, result.stdout.decode('utf-8', 'replace').replace('\r\n', '\n')

    def test_one_failure_fails_the_run_and_the_other_suites_still_run(self):
        self.suite('a', "print('a ran')")
        self.suite('b', "import sys; print('b ran', flush=True); sys.exit('b broke')")
        self.suite('c', "print('c ran')")
        code, output = self.run_suites()
        self.assertEqual(code, 1, output)
        self.assertIn('1 of 3 suite(s) FAILED:\n  - _test_b.py', output)
        for expected in ('a ran', 'b ran', 'b broke', 'c ran'):
            self.assertIn(expected, output)

    def test_output_stays_whole_and_in_name_order(self):
        # The first suite ends last, so printing on completion would put it second.
        self.suite('a', "import time\nfor i in range(5): print('a', i, flush=True); time.sleep(0.1)")
        self.suite('b', "for i in range(5): print('b', i, flush=True)")
        code, output = self.run_suites('--jobs', '2')
        self.assertEqual(code, 0, output)
        lines = [line for line in output.splitlines() if line[:2] in ('a ', 'b ')]
        self.assertEqual(lines, [f'{name} {i}' for name in 'ab' for i in range(5)])

    def test_suites_run_at_the_same_time(self):
        self.suite('a', MEET.format(mine='a.here', other='b.here', patience=30))
        self.suite('b', MEET.format(mine='b.here', other='a.here', patience=30))
        code, output = self.run_suites('--jobs', '2')
        self.assertEqual(code, 0, output)

    def test_one_job_runs_them_in_turn(self):
        self.suite('a', MEET.format(mine='a.here', other='b.here', patience=0.3))
        self.suite('b', MEET.format(mine='b.here', other='a.here', patience=0.3))
        code, output = self.run_suites('--jobs', '1')
        self.assertEqual(code, 1, output)
        self.assertIn('1 of 2 suite(s) FAILED:\n  - _test_a.py', output)

    def test_characters_outside_the_console_encoding_are_printed(self):
        self.suite('a', "import sys; sys.stdout.buffer.write('जीवन\\n'.encode('utf-8'))")
        code, output = self.run_suites()
        self.assertEqual(code, 0, output)
        self.assertIn('जीवन', output)

    def test_zero_jobs_is_refused(self):
        code, output = self.run_suites('--jobs', '0')
        self.assertEqual(code, 2, output)


if __name__ == '__main__':
    unittest.main()
