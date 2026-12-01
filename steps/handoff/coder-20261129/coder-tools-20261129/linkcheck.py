"""Check that every relative file link in the given Markdown files resolves (repo-relative to the file's folder).

    python linkcheck.py REPO FILE [FILE ...]

Only file existence is checked (anchors are not resolved). Exit 1 when a link does not resolve.
"""
import re
import sys
from pathlib import Path

LINK = re.compile(r"\]\(([^)\s]+)\)")


def main():
    repo = Path(sys.argv[1])
    bad = 0
    for name in sys.argv[2:]:
        path = repo / name
        text = path.read_text(encoding="utf-8")
        checked = 0
        for target in LINK.findall(text):
            if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                continue
            clean = target.split("#", 1)[0]
            if not clean:
                continue
            checked += 1
            resolved = (path.parent / clean).resolve()
            if not resolved.exists():
                bad += 1
                print("MISSING %s -> %s" % (name, target))
        print("%s: %d file links checked" % (name, checked))
    raise SystemExit(1 if bad else 0)


if __name__ == "__main__":
    main()
