"""Every relative file link of every Markdown file under docs/spec (recursively), plus the catalogue README, the
journal, the plan and steps/current.md: does the target file exist? For a link with a fragment into a file that has
explicit anchors (`<a id="…">`), is the fragment one of them?

    python linkcheck_all.py

Prints every missing file and every unknown explicit-anchor fragment; a summary line; exit 1 when something is missing.
"""
import os
import re
import sys
import urllib.parse
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
ROOTS = ["docs/spec"]
EXTRA = ["tests/doc_examples/README.md", "steps/docs-edits-log.md", "next_core_tasks_v3.md", "steps/current.md"]
LINK = re.compile(r"\]\(([^)\s]+)\)")
LINK_REF = re.compile(r"^\[[^\]]+\]:\s*(\S+)")
ANCHOR = re.compile(r'<a\s+(?:id|name)="([^"]+)"')


def anchors(path):
    return set(ANCHOR.findall(path.read_text(encoding="utf-8", errors="replace")))


def main():
    files = []
    for root in ROOTS:
        for folder, _, names in os.walk(REPO / root):
            for name in names:
                if name.endswith(".md"):
                    files.append(Path(folder) / name)
    files += [REPO / name for name in EXTRA]
    missing, unknown, checked, slug = [], [], 0, 0
    cache = {}
    for path in files:
        text = path.read_text(encoding="utf-8", errors="replace")
        targets = LINK.findall(text) + LINK_REF.findall(text)
        for target in targets:
            if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("//"):
                continue
            bare, _, fragment = target.partition("#")
            bare = bare.partition("?")[0]
            if bare == "":
                dest = path
            else:
                dest = (path.parent / urllib.parse.unquote(bare)).resolve()
            checked += 1
            if not dest.exists():
                missing.append((path.relative_to(REPO).as_posix(), target))
                continue
            if fragment and dest.is_file() and dest.suffix == ".md":
                if dest not in cache:
                    cache[dest] = anchors(dest)
                known = cache[dest]
                if known and urllib.parse.unquote(fragment) not in known:
                    unknown.append((path.relative_to(REPO).as_posix(), target))
                elif not known:
                    slug += 1
    for row in missing:
        print("MISSING FILE  %s -> %s" % row)
    for row in unknown:
        print("UNKNOWN ANCHOR %s -> %s" % row)
    print("markdown files %d, relative links %d, missing files %d, unknown explicit anchors %d (heading-slug fragments not resolved: %d)" % (
        len(files), checked, len(missing), len(unknown), slug))
    raise SystemExit(1 if missing or unknown else 0)


if __name__ == "__main__":
    main()
