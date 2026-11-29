"""Part 2 of the Haiku task (tests/parser): evidence table for the candidates (SONNET-HAIKU-TESTMIG-20261129-14/15).

Reads the base commit 2b3f59f0a with `git show` only and the candidate list owner=haiku of files.tsv at the Sonnet
revision (dev/test_migration/sonnet/files.tsv in the working tree). Writes:
  part2/evidence-parser.tsv   one row per candidate: tree, fn/sub headers, registration, audit category,
                              expectation entries, provenance origins, manifest membership (03-l1), profile readers
  part2/evidence-summary.txt  counts by tree and by reader
Usage: python -I -B build_part2.py
"""
import csv
import io
import json
import subprocess
from collections import Counter
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
BASE = "2b3f59f0a"
HERE = Path(__file__).resolve().parent
FILES_TSV = REPO / "dev/test_migration/sonnet/files.tsv"
# -25 (Sonnet): three current sources with fn 0 and sub 0: the old message head receiveMessage. Each has an exit 0 P0 tree
# in expectations.json. The audit does not list them, so the category is assigned here (Haiku, not the audit).
EXTRA_CURRENT = [
    "tests/parser/current/receiveMessage_colon_paren.lmx",
    "tests/parser/current/receiveMessage_paren.lmx",
    "tests/parser/current/receiveMessage_vertical.lmx",
]
EXTRA_CATEGORY = "old_message_parse_tree_positive"


def gshow(path):
    return subprocess.run(["git", "-C", str(REPO), "show", f"{BASE}:{path}"], capture_output=True, check=True).stdout


def gtext(path):
    return gshow(path).decode("utf-8")


def candidates():
    """current and imported: owner haiku, kind source, a fn or sub header (files.tsv columns fn, sub);
    previous-l1: every owner haiku row of the tree (goldens and the divergence map)."""
    rows = list(csv.DictReader(io.StringIO(FILES_TSV.read_text(encoding="utf-8")), delimiter="	"))
    out = []
    for r in rows:
        p = r["path"]
        if r["owner"] != "haiku" or not p.startswith("tests/parser/"):
            continue
        fn = int(r["fn"] or 0)
        sub = int(r["sub"] or 0)
        if p.startswith(("tests/parser/current/", "tests/parser/imported/")):
            if r["kind"] == "source" and (fn or sub or p in EXTRA_CURRENT):
                out.append({"path": p, "fn": fn, "sub": sub, "registered": r["registered"]})
        elif p.startswith("tests/parser/previous-l1/"):
            out.append({"path": p, "fn": fn, "sub": sub, "registered": r["registered"]})
    return out


def tree_of(p):
    parts = p.split("/")
    return parts[2] if len(parts) > 2 else ""


def main():
    cands = candidates()
    audit = json.loads(gtext("docs/tasks/29-Nov-2026-2/LMX/tests/LEGACY_CALL_DATA_AUDIT_2026-11-29.json"))
    audit_cat = {}
    for entry in audit.get("active_l2_sources", []):
        pass
    for key in ("current_p0_fn_sub_sources",):
        for item in audit.get(key, []):
            if isinstance(item, dict):
                audit_cat[item["path"]] = item.get("category", "")
    # categories of the audit rows (path + category) anywhere in the JSON
    def walk(o):
        if isinstance(o, dict):
            if "path" in o and "category" in o:
                audit_cat.setdefault(o["path"], o["category"])
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(audit)
    for p in EXTRA_CURRENT:
        audit_cat.setdefault(p, EXTRA_CATEGORY)

    expectations = json.loads(gtext("tests/parser/current/expectations.json"))
    exp_count = Counter(e["path"] for e in expectations)

    prov = json.loads(gtext("provenance/parser-tests.json"))
    origins = {r["path"]: r["origins"] for r in prov["files"]}
    manifest_rec = [r for r in prov["files"] if any(o["stage"] == "03-l1" and o["path"] == "tests/l1/legacy_p0_manifest.txt" for o in r["origins"])]
    manifest_lines = gtext(manifest_rec[0]["path"]).lstrip("\ufeff").splitlines()
    manifest_names = {l.split()[0].replace("\\", "/") for l in manifest_lines if l.strip() and not l.startswith("#")}

    div = json.loads(gtext("tests/parser/previous-l1/divergences.json"))
    div_names = {e["name"].replace("\\", "/") for e in div}

    rows = []
    for c in cands:
        p = c["path"]
        tree = tree_of(p)
        org = origins.get(p, [])
        org_txt = ";".join(f"{o['stage']}:{o['path']}" for o in org)
        in_manifest = "no"
        for o in org:
            if o["stage"] == "03-l1" and o["path"].replace("\\", "/") in manifest_names:
                in_manifest = "yes"
        if tree == "current":
            readers = "tools/run_parser.py --profile current (expectations.json)"
        elif tree == "imported":
            readers = ("tools/run_parser.py --profile historical (манифест 03-l1)" if in_manifest == "yes"
                       else "не читается манифестом 03-l1")
        elif tree == "previous-l1":
            rel = p[len("tests/parser/previous-l1/"):]
            named = any(str(e.get("stdout_file", "")).replace("\\", "/") in (rel, p) for e in div)
            readers = ("tools/run_parser.py --profile previous-l1 (divergences.json stdout_file)" if named
                       else "не читается run_parser previous-l1 (нет в divergences.json)")
            in_manifest = "yes" if named else "no"
        else:
            readers = ""
        rows.append({
            "path": p,
            "tree": tree,
            "fn": c["fn"],
            "sub": c["sub"],
            "registered": c["registered"],
            "audit_category": audit_cat.get(p, ""),
            "expectation_entries": exp_count.get(p, 0),
            "provenance_origins": org_txt,
            "manifest_03_l1": in_manifest,
            "run_parser_readers": readers,
        })

    cols = ["path", "tree", "fn", "sub", "registered", "audit_category", "expectation_entries", "provenance_origins",
            "manifest_03_l1", "run_parser_readers"]
    with (HERE / "evidence-parser.tsv").open("w", encoding="utf-8", newline="\n") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

    by_tree = Counter(r["tree"] for r in rows)
    by_read = Counter((r["tree"], r["manifest_03_l1"]) for r in rows)
    by_cat = Counter((r["tree"], r["audit_category"]) for r in rows)
    summary = [f"candidates {len(rows)}", f"by tree {dict(by_tree)}", f"imported by manifest {dict((k[1], v) for k, v in by_read.items() if k[0]=='imported')}",
               f"audit categories {dict((k[1], v) for k, v in by_cat.items() if k[0]=='current')}",
               f"previous-l1 divergence names {len(div_names)}", f"manifest cases {len(manifest_names)}"]
    (HERE / "evidence-summary.txt").write_text("\n".join(summary) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(summary))


if __name__ == "__main__":
    main()
