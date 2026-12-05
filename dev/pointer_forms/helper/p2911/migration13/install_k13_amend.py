#!/usr/bin/env python3
"""Task p2911 amendment (Request CODER-HELPER-CORPUS-MIGRATION-20261204-13): install the
linux-s5-09 receipt GRAPH-AFTER dumps as .expected for the class-(4a) eight and the two
amendment-2 class-(2) rows. The dump is written only when its sha16 equals the verdict's
`interp:` hash. Light, read-only on the receipts; no builds, no lock.

Run inside WSL: python3 -I /mnt/c/Nyasha_Planet/LMX/dev/pointer_forms/helper/p2911/migration13/install_k13_amend.py
"""
import hashlib
import os
import re
import sys

BASE = "/opt/apps/LMX/build2/opus-lw/linux-s5-09"
PARTS = [BASE + "/graph-part%d/graph-rows" % p for p in (1, 2, 3, 4)]
OUT = "/mnt/c/Nyasha_Planet/LMX/dev/pointer_forms/sonnet/s5/tests/graph"

AFTER_RE = re.compile(rb"GRAPH-AFTER-BEGIN\n(.*?)GRAPH-AFTER-END\n", re.S)

ROWS = [
    # class (4a): the pin already agrees; the drift is print-only -> .expected = the receipt
    "known_data_ambiguous", "merge_held", "merge_nested_part", "copy_declaration_refused",
    "selector_ambiguous", "declsel_b10", "computed_data_named", "data_declared_method",
    # amendment 2: both verified class (2); .expected = the receipt (kept, as the other class-2 rows)
    "declare_merge", "declaration_site_reference",
]


def sha16(b):
    return hashlib.sha256(b).hexdigest()[:16]


def find_row(name):
    for p in PARTS:
        d = p + "/" + name
        if os.path.isfile(d + "/interp.log"):
            return p, d
    return None, None


bad = 0
for name in ROWS:
    part, d = find_row(name)
    if not d:
        print("MISS %s: no receipt row" % name)
        bad += 1
        continue
    with open(d + "/interp.log", "rb") as f:
        data = f.read()
    m = AFTER_RE.search(data)
    with open(d + ".verdict", "rb") as f:
        verdict = f.read()
    vh = re.search(rb"interp:([0-9a-f]{16})", verdict)
    if m is None or vh is None:
        print("MISS %s: no dump or no interp hash in verdict" % name)
        bad += 1
        continue
    after = m.group(1)
    ok = sha16(after) == vh.group(1).decode()
    dst = OUT + "/" + name + ".expected"
    old = open(dst, "rb").read() if os.path.isfile(dst) else None
    if not ok:
        print("REFUSE %s: after %s != verdict interp:%s (nothing written)"
              % (name, sha16(after), vh.group(1).decode()))
        bad += 1
        continue
    with open(dst, "wb") as f:
        f.write(after)
    print("OK %s: %s -> %s (%d bytes; was %s, %s bytes)"
          % (name, part.rsplit("/", 2)[-2], sha16(after), len(after),
             sha16(old) if old is not None else "-", len(old) if old is not None else 0))
print("installed %d of %d; refusals: %d" % (len(ROWS) - bad, len(ROWS), bad))
sys.exit(1 if bad else 0)
