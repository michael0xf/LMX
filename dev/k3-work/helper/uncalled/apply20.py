#!/usr/bin/env python3
"""Apply exactly the twenty CANDIDATE rows of RIGHT-LIST-CHECK-20261225.tsv to one tree (helper, 25 December 2026).

Usage: python apply20.py <tree root>
Each candidate row is matched to one removal target: a hand_rows target (file, method, group) when the row has a group,
otherwise the component target (file, method) that is unique in the components. Nothing else is removed; the log has one
line per removal and the count must be twenty. The tree is a COPY made for the judgement; never run this on a shared tree.
"""
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from apply_all import load_targets  # noqa: E402
from remove_methods import remove_methods  # noqa: E402
import hand_rows  # noqa: E402


def main(tree):
    with open(HERE / "MANIFEST.tsv", encoding="utf-8", newline="") as handle:
        manifest = {row["row"]: row for row in csv.DictReader(handle, delimiter="\t")}
    with open(HERE / "RIGHT-LIST-CHECK-20261225.tsv", encoding="utf-8", newline="") as handle:
        candidates = [row for row in csv.DictReader(handle, delimiter="\t")
                      if row["verdict"].startswith("CANDIDATE")]
    components = load_targets()
    hand = list(hand_rows.TARGETS)
    chosen = []
    for cand in sorted(candidates, key=lambda row: int(row["row"])):
        row = manifest[cand["row"]]
        assert row["method"] == cand["method"], (cand["row"], row["method"], cand["method"])
        name, method, group = Path(row["file"]).name, row["method"], row["group"] or None
        hits = [t for t in hand if Path(t[0]).name == name and t[1] == method and t[2] == group]
        if not hits:
            hits = [t for t in components if Path(t[0]).name == name and t[1] == method and len(t) == 2]
        if len(hits) != 1:
            raise SystemExit(f"row {cand['row']} {name} {method} {group}: {len(hits)} targets, not applied")
        chosen.append(hits[0])
    if len(chosen) != 20 or len(set(chosen)) != 20:
        raise SystemExit(f"expected twenty distinct targets, found {len(chosen)}")
    for line in remove_methods(tree, chosen):
        print(line)
    print(f"candidates applied: {len(chosen)}")


if __name__ == "__main__":
    main(sys.argv[1])
