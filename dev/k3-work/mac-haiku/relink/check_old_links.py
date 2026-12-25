#!/usr/bin/env python3
"""check_old_links.py REV: links to OLD commits left in a commit's files.

An old commit is a key of the GitHub report, of the GitLab full-history report or of the rule-6 map, or the old main.
A link is a GitHub or GitLab or Bitbucket URL of the repository whose commit SHA (full or abbreviated, at least 7
characters) is an old commit. Reads the tree of REV with git grep (no checkout, nothing written)."""
import bisect
import json
import re
import subprocess
import sys
from pathlib import Path

HIST = Path("/private/tmp/claude-501/s/481412391856/scratchpad/hist")
OLD_MAIN = "43981fc237f54a0f3aba678fe2af357a6956b472"
HERE = Path(__file__).resolve().parent
LINK = re.compile(
    r"(?:michael0xf/lmx/(?:-/)?(?:blob|tree|commit|raw|src)/|mtkravchenko/lmx/(?:src|commits|raw|blob|tree)/)"
    r"(?P<sha>[0-9a-f]{7,40})(?![0-9a-z])",
    re.IGNORECASE,
)


def keys_of(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    keys = set(data.get("commits", {}).keys())
    keys |= set(data.get("dropped_frontiers", {}) or {})
    keys |= set(data.get("gone", []) or [])
    return {k.lower() for k in keys}


def main(rev):
    old = keys_of(HIST / "fast15" / "report.json") | keys_of(HIST / "full" / "report.json")
    old |= keys_of(HERE / "extra.json")
    old.add(OLD_MAIN)
    ordered = sorted(old)
    grep = subprocess.run(["git", "grep", "-n", "-I", "-i", "-E",
                           r"(michael0xf/lmx/(-/)?(blob|tree|commit|raw|src)/|mtkravchenko/lmx/(src|commits|raw|blob|tree)/)[0-9a-f]{7,40}",
                           rev], capture_output=True, text=True)
    if grep.returncode not in (0, 1):
        sys.exit(grep.stderr)
    hits = {}
    seen = 0
    for line in grep.stdout.splitlines():
        parts = line.split(":", 3)
        if len(parts) < 4:
            continue
        _, path, number, text = parts
        for m in LINK.finditer(text):
            seen += 1
            token = m.group("sha").lower()
            i = bisect.bisect_left(ordered, token)
            if token == OLD_MAIN or (i < len(ordered) and ordered[i].startswith(token)):
                hits.setdefault(path, []).append(f"{number}: {m.group(0)}")
    print(f"links to repository commits seen: {seen}; links to old commits: {sum(len(v) for v in hits.values())} in {len(hits)} files")
    for path in sorted(hits):
        print(f"  {path}: {len(hits[path])}  e.g. line {hits[path][0]}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "HEAD")
