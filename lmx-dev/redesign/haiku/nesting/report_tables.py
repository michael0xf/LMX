"""H19 report generator (scratch tool): writes the recount tables of REPORT.md from the scratch outputs and the catalogue.

usage: gen_report.py RECOUNT_DIR OUT_MD
"""
import csv
import hashlib
import sqlite3
import sys
from collections import Counter, defaultdict
import os
from pathlib import Path

ROOT = Path(os.environ.get("LMX_REPO") or Path(__file__).resolve().parents[4]).resolve()
DB = ROOT / "build/lmx_dev/catalogue/catalogue.sqlite"
RECOUNT = Path(sys.argv[1])
OUT = Path(sys.argv[2])
BS = chr(92)


def read(path):
    with path.open(encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def main():
    groups = read(RECOUNT / "groups.tsv")
    moved = read(RECOUNT / "calls-moved.tsv")
    con = sqlite3.connect("file:" + DB.as_posix() + "?mode=ro", uri=True)
    fresh = {}
    for fid, path, sha in con.execute("SELECT id, path, sha256 FROM file"):
        disk = ROOT / path
        fresh[fid] = path if disk.exists() and hashlib.sha256(disk.read_bytes()).hexdigest() == sha else None
    nodes = {nid: (fid, line) for nid, fid, line in con.execute("SELECT id, file, line FROM node")}
    atoms = defaultdict(list)
    for name, via, fid in con.execute("SELECT r.name, r.via, n.file FROM ref r JOIN node n ON n.id = r.node "
                                      "WHERE r.via IN ('atom', 'value')"):
        if fresh.get(fid):
            atoms[name].append(fresh[fid])
    per_group_moves = defaultdict(list)
    for row in moved:
        per_group_moves[row["group"]].append(row)
    status_count = Counter(row["status"] for row in groups)

    lines = []
    lines.append("## Counts by status (group names)")
    lines.append("")
    lines.append("| status | names |")
    lines.append("| --- | ---: |")
    for status, count in status_count.most_common():
        lines.append(f"| {status} | {count} |")
    lines.append("")
    lines.append(f"Group names: {len(groups)}. Calls to rewrite (deduplicated by position and written name): {len(moved)}.")
    lines.append("")
    lines.append("## Candidates: one calling sibling group (nest under it)")
    lines.append("")
    lines.append("| group (now) | nested under (new full name) | caller sibling | calls | new path of each call (from the caller) | non-call references to rewrite | files touched |")
    lines.append("| --- | --- | --- | ---: | --- | ---: | --- |")
    candidates = [row for row in groups if row["status"] == "candidate"]
    for row in sorted(candidates, key=lambda r: r["group"]):
        name = row["group"]
        caller = row["caller"]
        parent = name.rsplit(BS, 1)[0] if BS in name else ""
        last = name.split(BS)[-1]
        new_full = (parent + BS if parent else "") + caller.split(BS)[-1] + BS + last
        calls = per_group_moves.get(name, [])
        paths = Counter(c["written_after"] for c in calls)
        path_text = "; ".join(f"`{p}`" + (f" ×{n}" if n > 1 else "") for p, n in sorted(paths.items()))
        non_call = sum(len(v) for k, v in atoms.items() if k == name or k.startswith(name + BS))
        files = sorted({c["file"] for c in calls} | set(row["files_touched"].split(", ") if row["files_touched"] else []))
        lines.append(f"| `{name}` | `{new_full}` | `{caller}` | {len(calls)} | {path_text} | {non_call} | "
                     + "<br>".join(f.split("/")[-1] for f in files) + " |")
    lines.append("")
    lines.append("## Module-level groups (no parent: the sibling is another module; decision for the lead)")
    lines.append("")
    for row in sorted((r for r in groups if r["status"] == "module (decision)"), key=lambda r: r["group"]):
        lines.append(f"- `{row['group']}`: only caller `{row['caller']}` ({row['external_calls']} calls)")
    lines.append("")
    lines.append("## Stay: two or more sibling callers, calls from the parent level, or a formed method below")
    lines.append("")
    lines.append("Stay names (count by reason): "
                 + ", ".join(f"{s}: {c}" for s, c in Counter(r["status"] for r in groups if r["status"].startswith("stay")).most_common()))
    lines.append("")
    lines.append("## Called from nowhere (no external transition; not nested by the rule)")
    lines.append("")
    nowhere = sorted(r["group"] for r in groups if r["status"] == "nowhere")
    lines.append(f"{len(nowhere)} names: " + ", ".join(f"`{n}`" for n in nowhere))
    lines.append("")
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print("written", OUT, "lines", len(lines))


if __name__ == "__main__":
    main()
