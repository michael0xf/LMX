#!/usr/bin/env python3
# tools/docs_spec_manifest.py ROOT [fix] : the entries of docs/spec/ARCHIVE_MANIFEST.json against the files they name (sha256 and
# size). Without `fix` it reports the stale entries and exits 1; with `fix` it rewrites only the stale sha256 and size of those
# entries. tools/k3_share_paths.sh runs it, without `fix`, when a named path lies under docs/spec. Written as spec_manifest.py by
# Opus and renamed here to say what it does; the logic is unchanged (the unused import of re is gone).
import hashlib, json, sys
from pathlib import Path

root = Path(sys.argv[1]); m = root / "docs/spec/ARCHIVE_MANIFEST.json"
t = m.read_bytes().decode("utf-8"); stale = []
for e in json.loads(t)["files"]:
    p = m.parent / e["path"]
    b = p.read_bytes() if p.is_file() else None
    key = "bytes" if "bytes" in e else "size"
    if b is None: stale.append(e["path"] + " MISSING"); continue
    h = hashlib.sha256(b).hexdigest()
    if h != e["sha256"] or len(b) != e[key]:
        stale.append(e["path"])
        if sys.argv[2:] == ["fix"]:
            # by its path: two entries may name equal files, whose sums are one
            i = t.index('"path": ' + json.dumps(e["path"], ensure_ascii=False)); a = t.rfind("{", 0, i); z = t.index("}", i)
            assert t[a:z].count(e["sha256"]) == 1, e["path"]
            row = t[a:z].replace(e["sha256"], h).replace('"%s": %d' % (key, e[key]), '"%s": %d' % (key, len(b)))
            t = t[:a] + row + t[z:]
if sys.argv[2:] == ["fix"] and stale: m.write_bytes(t.encode("utf-8"))
print("spec manifest stale:", len(stale), stale)
sys.exit(1 if stale and sys.argv[2:] != ["fix"] else 0)
