"""Call-recording gap of the catalogue (H18 step 1). Writes one row per call the catalogue does not record as a transition.

Inputs: the adjacent-call token list (count_calls_adjacent.py output) and the catalogue, read-only.
Each adjacent path call (not a door, sizeof, sys operator or bare operator) is looked up among the catalogue's
transition references on the same file and line. Unmatched calls are classified:
  atom-method   : a reference on that line with via=atom resolves to a method declaration
  atom-other    : a reference via=atom resolves to a CODE or DATA declaration
  unrecorded    : no reference at all on that line
usage: calls_gap.py TOKENS_TSV OUT_TSV
"""
import hashlib
import sqlite3
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
DB = ROOT / "build2/lmx_dev/catalogue/catalogue.sqlite"
TOKENS = Path(sys.argv[1])
OUT = Path(sys.argv[2])


def kind(path: str) -> str:
    if path.startswith(("c.", "py.")):
        return "door"
    if path in ("sizeof", "c.sizeof"):
        return "sizeof"
    if path.startswith("sys" + chr(92)):
        return "sys"
    if path in ("length", "parent", "count", "capacity"):
        return "bare-operator"
    return "path"


def same_name(name: str, written: str) -> bool:
    return name == written or name.endswith(chr(92) + written)


def main() -> None:
    con = sqlite3.connect("file:" + DB.as_posix() + "?mode=ro", uri=True)
    files = {}
    for fid, path, sha in con.execute("SELECT id, path, sha256 FROM file"):
        disk = ROOT / path
        files[fid] = (path, disk.exists() and hashlib.sha256(disk.read_bytes()).hexdigest() == sha)
    roles = {d: r for d, r in con.execute("SELECT id, role FROM decl")}
    refs = defaultdict(list)
    transitions = defaultdict(list)
    for name, via, decl, fid, line in con.execute(
            "SELECT r.name, r.via, r.decl, n.file, n.line FROM ref r JOIN node n ON n.id = r.node"):
        path, fresh = files.get(fid, (None, False))
        if not fresh:
            continue
        refs[(path, line)].append((via, name, decl))
        if via == "transition":
            transitions[(path, line)].append(name)

    rows = [line.split("\t") for line in TOKENS.read_text(encoding="utf-8").splitlines()[1:]]
    summary = Counter()
    gap = []
    for f, l, p in rows:
        k = kind(p)
        summary[k] += 1
        if k != "path":
            continue
        key = (f, int(l))
        pool = transitions.get(key, [])
        hit = next((i for i, n in enumerate(pool) if same_name(n, p)), None)
        if hit is not None:
            pool.pop(hit)
            summary["path recorded as transition"] += 1
            continue
        same = [(v, n, d) for v, n, d in refs.get(key, []) if same_name(n, p)]
        if same:
            if any(roles.get(d) == "method" for _, _, d in same):
                category = "atom-method"
            else:
                category = "atom-other"
        elif refs.get(key):
            category = "unrecorded (line has refs, not this name)"
        else:
            category = "unrecorded (no refs on line)"
        summary["path not a transition: " + category] += 1
        gap.append((f, int(l), p, category))

    with OUT.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write("file\tline\tcall\tcatalogue_status\n")
        for f, l, p, category in sorted(gap):
            handle.write(f"{f}\t{l}\t{p}\t{category}\n")
    for key, value in sorted(summary.items()):
        print(value, key)
    print("gap rows written", len(gap), "to", OUT)


if __name__ == "__main__":
    main()
