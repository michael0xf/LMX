# Builds ORACLE-OPERATIONS-20261222.txt and the table of the .md from the portions (operations_N.py).
import sys, importlib, io
sys.path.insert(0, "dev/k3-actors/fable/oracle")
from oracle_lib import *
recs = reference(); parts = []
for k in range(1, 20):
    try: parts.append(importlib.import_module(f"operations_{k}"))
    except ModuleNotFoundError: break
seen = {}; txt = []; rows = []
for k, p in enumerate(parts, 1):
    rows.append(f"\n### Portion {k}: {len(p.E)} records\n\n| Record | Source | Expected | The sentence |\n| --- | --- | --- | --- |")
    for n in sorted(p.E):
        assert n not in seen, n; seen[n] = k
        txt.append(record(recs, n, p.E[n]))
        src = source(recs, n).rstrip("\n").replace("\n", " ⏎ ").replace("|", "\\|")
        kind = p.E[n].strip() if isinstance(p.E[n], str) else "graph"
        rows.append(f"| {n} | `{src}` | {kind} | {p.WHY[n]} |")
io.open("dev/k3-actors/fable/ORACLE-OPERATIONS-20261222.txt", "wb").write(b"".join(txt))
head = io.open("dev/k3-actors/fable/oracle/operations_head.md", encoding="utf-8").read()
io.open("dev/k3-actors/fable/ORACLE-OPERATIONS-20261222.md", "w", encoding="utf-8", newline="\n").write(head.rstrip("\n") + "\n\n## The records\n" + "\n".join(rows) + "\n")
print(len(seen), "records in", len(parts), "portions")
