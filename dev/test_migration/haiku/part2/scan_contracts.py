"""Scan the tracked docs/spec files for the contract cases of rule 41 (SONNET-HAIKU-TESTMIG-20261129-27).

Read-only: each file is read from the working tree (git ls-files). Prints the count and two example places per case.
Usage: python -I -B scan_contracts.py
"""
import re
import subprocess
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")

CASES = [
    ("return: @Name\\ (typed result with a path)", re.compile(r"return:\s*@[A-Za-z_]\w*\\")),
    ("declaration TYPE @Name\\x (not a VALUE address)", re.compile(r"(?<![\w(])@[A-Za-z_]\w*\\[A-Za-z]\w*\s*:")),
    ("@@Name: declaration (depth 2)", re.compile(r"@@[A-Za-z_][\w.]*:")),
    ("return: @@", re.compile(r"return:\s*@@")),
    ("return: @ (bare, end of line or comment)", re.compile(r"return:\s*@\s*(#.*)?$")),
    ("return: @Type (typed result)", re.compile(r"return:\s*@[A-Za-z_]\w*")),
    ("cast: (@)", re.compile(r"cast:\s*\(@\)")),
    ("sizeof(@", re.compile(r"sizeof\(@")),
    ("cast: (const: @", re.compile(r"cast:\s*\(const:\s*@")),
    ("@c.Type: declaration", re.compile(r"@c\.[A-Za-z_]\w*\s*:")),
    ("return: const:", re.compile(r"return:\s*const:")),
    ("const: @ declaration (receiver form)", re.compile(r"const:\s*@")),
    ("@int: declaration (typed reference to int)", re.compile(r"@int\s*:")),
]


def main():
    files = subprocess.run(["git", "-C", str(REPO), "ls-files", "docs/spec"], capture_output=True, check=True).stdout.decode("utf-8").split("\n")
    counts = {name: 0 for name, _ in CASES}
    where = {name: [] for name, _ in CASES}
    for f in files:
        if not f.endswith((".md", ".lm2", ".lm3", ".lmx")):
            continue
        path = REPO / f
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for i, line in enumerate(text.split("\n"), 1):
            for name, rx in CASES:
                if rx.search(line):
                    counts[name] += 1
                    if len(where[name]) < 2:
                        where[name].append(f"{f}:{i}")
    for name, _ in CASES:
        print(f"{counts[name]:6}  {name}  e.g. {where[name]}")


if __name__ == "__main__":
    main()
