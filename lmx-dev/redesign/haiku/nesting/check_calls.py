"""H19 checks on the rebuilt catalogue (scratch tool). Reads the catalogue read-only; rows are used only from files whose
stored SHA-256 equals the file on disk.

usage: h19_checks.py TOKENS_TSV OUT_GAP_TSV
Checks:
  calls      every token path call has a ref via transition or indirect with the same written name on the same line
  gap        the calls with no such ref, classified: atom-method (only atom or value refs by that name), unrecorded
  extra      transition or indirect refs that match no token call
  shapes     value refs are @ formations; formed refs sit on a method declaration; no transition lacks a method decl
"""
import hashlib
import re
import sqlite3
import sys
from collections import Counter, defaultdict
import os
from pathlib import Path

ROOT = Path(os.environ.get("LMX_REPO") or Path(__file__).resolve().parents[4]).resolve()
DB = ROOT / "build/lmx_dev/catalogue/catalogue.sqlite"
TOKENS = Path(sys.argv[1])
OUT = Path(sys.argv[2])
NAME = re.compile(r"[A-Za-z_][A-Za-z0-9_.\\]*")


def kind(path):
    if path.startswith(("c.", "py.")):
        return "door"
    if path == "sizeof":
        return "sizeof"
    if path.startswith("sys" + chr(92)):
        return "sys"
    if path in ("length", "parent", "count", "capacity"):
        return "bare-operator"
    return "path"


def main():
    con = sqlite3.connect("file:" + DB.as_posix() + "?mode=ro", uri=True)
    files = {}
    for fid, path, sha, producer in con.execute("SELECT id, path, sha256, producer FROM file"):
        disk = ROOT / path
        files[fid] = (path, disk.exists() and hashlib.sha256(disk.read_bytes()).hexdigest() == sha, producer)
    producers = Counter(p for _, fresh, p in files.values() if fresh)
    decl = {d: (role, name) for d, role, name in con.execute("SELECT id, role, name FROM decl")}
    refs = defaultdict(list)
    counts = Counter()
    for rid, name, via, did, fid, line, col in con.execute(
            "SELECT r.id, r.name, r.via, r.decl, n.file, n.line, n.col FROM ref r JOIN node n ON n.id = r.node"):
        path, fresh, _ = files.get(fid, (None, False, None))
        if not fresh:
            continue
        counts[via] += 1
        refs[(path, line)].append((via, name, did, col))
    print("fresh producers:", dict(producers))
    print("refs by via (fresh files):", dict(counts))

    tokens = [row.split("\t") for row in TOKENS.read_text(encoding="utf-8").splitlines()[1:]]
    path_calls = [(f, int(l), p) for f, l, p in tokens if kind(p) == "path"]
    recorded = Counter()
    gap = []
    matched_refs = set()
    for f, l, p in path_calls:
        items = refs.get((f, l), [])
        hit = [i for i, (via, name, did, col) in enumerate(items) if via in ("transition", "indirect") and name == p]
        if hit:
            recorded["transition" if items[hit[0]][0] == "transition" else "indirect"] += 1
            for i in hit:
                matched_refs.add((f, l, i))
            continue
        same = [via for via, name, did, col in items if name == p]
        status = "atom-method" if any(via in ("atom", "value") for via in same) else "unrecorded"
        gap.append((f, l, p, status))
    print("path calls:", len(path_calls), "recorded:", dict(recorded), "gap:", Counter(s for *_, s in gap))

    extra = []
    shapes = Counter()
    for (f, l), items in refs.items():
        for i, (via, name, did, col) in enumerate(items):
            if via in ("transition", "indirect") and (f, l, i) not in matched_refs:
                extra.append((f, l, name, via))
            if via == "transition":
                if did is None or decl.get(did, ("", ""))[0] != "method":
                    shapes["transition-without-method"] += 1
            if via == "value":
                shapes["value-is-method"] += 1 if decl.get(did, ("", ""))[0] == "method" else 0
    print("transition or indirect refs that match no token call:", len(extra))
    for item in extra[:10]:
        print("  EXTRA", item)
    print("shape counts:", dict(shapes))

    with OUT.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write("file\tline\tcall\tstatus\n")
        for f, l, p, status in sorted(gap):
            handle.write(f"{f}\t{l}\t{p}\t{status}\n")
    print("gap rows written:", len(gap), "to", OUT)


if __name__ == "__main__":
    main()
