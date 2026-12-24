# merge_rerun.py BASE BASE2 OUT (haiku, 24 December 2026): the per-case tables of the interpreted count over f9373e0f9, after the rerun of the
# cases that read the repository root (plan_rerun.py). Every row takes its old table unless it was rerun, then the new table of its rerun, named by
# the row's old index (table-N.md). Checks that each table names the case of its row. Reads BASE and BASE2, writes OUT/tables only.
import os, re, sys, shutil
BASE, BASE2, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
pop = [l.split("\t")[0] for l in open(os.path.join(BASE, "population.tsv"), encoding="utf-8").read().split("\n") if l and not l.startswith("#")]
idx = [l.split("\t") for l in open(os.path.join(BASE2, "rerun-index.tsv"), encoding="utf-8").read().split("\n")[1:] if l.strip()]
rerun = {int(r[1]): (int(r[0]), r[2], r[3]) for r in idx}
T_OLD = os.path.join(BASE, "full", "tables")
T_NEW = os.path.join(BASE2, "full", "tables")
D = os.path.join(OUT, "tables")
os.makedirs(D, exist_ok=True)
for f in os.listdir(D):
    os.remove(os.path.join(D, f))
kept = fresh = 0
missing = []
for n in range(len(pop)):
    if n in rerun:
        k, name, why = rerun[n]
        src = os.path.join(T_NEW, "table-%d.md" % k)
        if not os.path.exists(src):
            missing.append((n, name, why))
            continue
        shutil.copyfile(src, os.path.join(D, "table-%d.md" % n))
        fresh += 1
    else:
        src = os.path.join(T_OLD, "table-%d.md" % n)
        if os.path.exists(src):
            shutil.copyfile(src, os.path.join(D, "table-%d.md" % n))
            kept += 1
        else:
            missing.append((n, pop[n], "no table"))
def first_case(path):
    for l in open(path, encoding="utf-8"):
        if l.startswith("| "):
            c = [x.strip() for x in l.strip().strip("|").split("|")]
            if c and c[0] not in ("case", "") and not set(c[0]) <= set("-: "):
                return c[0]
    return None
wrong = []
for n in range(len(pop)):
    p = os.path.join(D, "table-%d.md" % n)
    if os.path.exists(p) and first_case(p) != pop[n]:
        wrong.append((n, pop[n], first_case(p)))
print("rows", len(pop), "kept old", kept, "rerun new", fresh, "tables now", len(os.listdir(D)))
print("missing", len(missing), missing[:10])
print("tables naming another case than their row:", len(wrong), wrong[:5])
