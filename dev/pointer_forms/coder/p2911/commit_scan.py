"""Inventory of what a commit would take: size, NUL bytes, CR bytes, the git attributes.

    python -I -B commit_scan.py [--skip FRAGMENT,FRAGMENT] [--list] PATH...

coder, 5 December 2026. Before `git add` by exact paths: every file of the listed paths (a directory is walked,
recursively) is read as bytes. Rules the inventory serves: a NUL byte may be tracked only under a `-text` path;
a file with CR bytes keeps them only under a `-text` path (elsewhere git normalizes CRLF to LF on add); nothing
large or foreign goes to git by accident. --skip takes comma-separated fragments of the relative path: a file
whose path contains a fragment is counted as skipped and not listed.
Default output: one line per directory (files, bytes, NUL, CR, text attribute kinds) and the list of files with
NUL, files with CR under a `text=auto` path, and files over 50 KB. --list prints every file.
"""
import subprocess
import sys
from collections import OrderedDict
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")


def attributes(rel):
    out = subprocess.run(["git", "-C", str(ROOT), "check-attr", "text", "eol", "--", rel], capture_output=True, text=True).stdout
    words = {}
    for line in out.splitlines():
        parts = line.split(": ")
        if len(parts) == 3:
            words[parts[1]] = parts[2]
    return "%s/%s" % (words.get("text", "?"), words.get("eol", "-"))


def main():
    args = sys.argv[1:]
    skips = []
    listing = False
    rest = []
    while args:
        if args[0] == "--skip":
            skips += [s for s in args[1].split(",") if s]
            args = args[2:]
        elif args[0] == "--list":
            listing = True
            args = args[1:]
        else:
            rest.append(args.pop(0))
    files = []
    for a in rest:
        p = ROOT / a
        if p.is_dir():
            files += sorted(q for q in p.rglob("*") if q.is_file())
        elif p.is_file():
            files.append(p)
        else:
            print("MISSING", a)
    dirs = OrderedDict()
    flagged = []
    skipped = 0
    for f in files:
        rel = f.relative_to(ROOT).as_posix()
        if any(s in rel for s in skips):
            skipped += 1
            continue
        data = f.read_bytes()
        has_nul = b"\0" in data
        has_cr = b"\r" in data
        attr = attributes(rel)
        top = rel.rsplit("/", 1)[0] if "/" in rel else "."
        d = dirs.setdefault(top, [0, 0, 0, 0, set()])
        d[0] += 1
        d[1] += len(data)
        d[2] += has_nul
        d[3] += has_cr
        d[4].add(attr)
        if listing or has_nul or (has_cr and not attr.startswith("-text") and not attr.startswith("unset")) or len(data) > 50000:
            flagged.append((rel, len(data), has_nul, has_cr, attr))
    total = [0, 0, 0, 0]
    # --list prints file lines only: the directory summaries name directories, and a summary
    # line ending in a path that matches a caller's filter once staged whole directories
    # (coder, 5 Dec 2026).
    if not listing:
        for top, d in dirs.items():
            print("%4d files %8d bytes NUL %3d CR %3d %-22s %s" % (d[0], d[1], d[2], d[3], ",".join(sorted(d[4])), top))
    for top, d in dirs.items():
        for i in range(4):
            total[i] += d[i]
    print("SUMMARY: %d files, %d bytes, with NUL %d, with CR %d, skipped %d" % (total[0], total[1], total[2], total[3], skipped))
    if not listing:
        print("== files with NUL, with CR outside a -text path, or over 50 KB")
    for rel, size, has_nul, has_cr, attr in flagged:
        print("%9d %s %s %-10s %s" % (size, "NUL" if has_nul else "   ", "CR " if has_cr else "   ", attr, rel))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
