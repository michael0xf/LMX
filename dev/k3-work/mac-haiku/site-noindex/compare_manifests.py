#!/usr/bin/env python3
"""Compare the input lists of two search-index manifests (the committed one and the one built from the recorded head's tracked
files): which documents are only in one, and whether the bytes of the shared ones are the same (sha256 in the manifest).
    python3 -B compare_manifests.py COMMITTED_MANIFEST BUILT_MANIFEST
Read-only; prints counts and examples, and writes the full lists next to the first argument's folder is NOT done here."""
import json
import sys
from collections import Counter

def load(path):
    manifest = json.load(open(path, encoding="utf-8"))
    return manifest, {entry["path"]: entry for entry in manifest["inputs"]}

committed, c = load(sys.argv[1])
built, b = load(sys.argv[2])
only_c = sorted(set(c) - set(b))
only_b = sorted(set(b) - set(c))
common = sorted(set(c) & set(b))
changed = [p for p in common if c[p]["sha256"] != b[p]["sha256"] or c[p]["bytes"] != b[p]["bytes"]]
print(f"documents: committed {len(c)}, built {len(b)}")
print(f"only in committed: {len(only_c)}; only in built: {len(only_b)}; shared: {len(common)}; shared with other bytes or sha: {len(changed)}")
def top(paths):
    return Counter("/".join(p.split("/")[:2]) if p.count("/") >= 2 else (p.split("/")[0] if "/" in p else "(root)") for p in paths)
print("only in committed, by folder:", dict(top(only_c).most_common(12)))
print("only in built, by folder:", dict(top(only_b).most_common(12)))
print("examples only in committed:", only_c[:8])
print("examples only in built:", only_b[:8])
print("examples changed:", changed[:8])
