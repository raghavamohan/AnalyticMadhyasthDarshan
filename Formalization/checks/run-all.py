"""Run the five check programs side by side and add up what they report.

Run:  python run-all.py      (about half a minute)
"""
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
NAMES = ["base", "matter-and-life", "exchange-and-value", "completion-and-jeevan", "person-and-society"]

running = [(n, subprocess.Popen([sys.executable, str(HERE / f"{n}.py")], stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                encoding="utf-8")) for n in NAMES]
passed = total = 0
clean = True
for name, program in running:
    text = program.communicate()[0]
    end = re.search(r"(\d+) of (\d+) checks pass\s*$", text)
    clean &= program.returncode == 0 and end is not None
    if end:
        passed, total = passed + int(end[1]), total + int(end[2])
    print(f"{name:24}{end[0].strip() if end else 'stopped early'}")
    for line in text.splitlines():
        if line.startswith("FAIL") or not end:
            print("    " + line)
print(f"{'all five':24}{passed} of {total} checks pass")
sys.exit(0 if clean else 1)
