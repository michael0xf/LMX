# plan_rerun.py BASE BASE2 FINDER (haiku, 24 December 2026): the rows the count over f9373e0f9 must run again: the cases that read the root of the
# repository (finder's ROOT-READ-CASES.tsv and the 13 whose path is a variable) that have a table, and the rows that have no table yet.
# Writes BASE2/population.tsv (the comment lines on top, then the rows to run in population order) and BASE2/rerun-index.tsv. Reads BASE only.
import os, sys
BASE, BASE2, FINDER = sys.argv[1], sys.argv[2], sys.argv[3]
VAR13 = ["interpreter_random_s1", "interpreter_random_s2", "interpreter_random_s3", "shared_ref_1", "shared_ref_2", "shared_ref_3",
         "shared_ref_4", "shared_ref_5", "service_text", "builder_continue", "kernel_lines", "native_rows_check", "rows_interpreted"]
lines = open(os.path.join(BASE, "population.tsv"), encoding="utf-8").read().split("\n")
head = [l for l in lines if l.startswith("#")]
rows = [l for l in lines if l and not l.startswith("#")]
names = [r.split("\t")[0] for r in rows]
redo_src = [l.split("\t")[0] for l in open(FINDER, encoding="utf-8").read().split("\n")[1:] if l.strip()]
redo = set(redo_src) | set(VAR13)
tdir = os.path.join(BASE, "full", "tables")
done, noname = {}, []
for i in range(len(rows)):
    p = os.path.join(tdir, "table-%d.md" % i)
    if not os.path.exists(p):
        continue
    name = None
    for l in open(p, encoding="utf-8"):
        if l.startswith("| "):
            c = [x.strip() for x in l.strip().strip("|").split("|")]
            if c and c[0] not in ("case", "") and not set(c[0]) <= set("-: "):
                name = c[0]
                break
    done[i] = name
    if name is None:
        noname.append(i)
# every table must name the case of its own row
mism = [i for i, n in done.items() if n is not None and n != names[i]]
rerun = [i for i in range(len(rows)) if i not in done or names[i] in redo]
redo_done = [i for i in done if names[i] in redo]
not_done = [i for i in range(len(rows)) if i not in done]
print("population rows:", len(rows), "tables:", len(done), "without a name:", len(noname), "name differs from row:", len(mism))
print("finder cases:", len(redo_src), "variable-path cases:", len(VAR13), "of them in population:", sum(1 for n in redo if n in names))
print("redo names not in population:", sorted(n for n in redo if n not in names))
print("not done:", len(not_done), "redo with a table:", len(redo_done), "rows to run:", len(rerun))
os.makedirs(os.path.join(BASE2, "full"), exist_ok=True)
with open(os.path.join(BASE2, "population.tsv"), "w", encoding="utf-8", newline="\n") as f:
    for h in head:
        f.write(h + "\n")
    for i in rerun:
        f.write(rows[i] + "\n")
with open(os.path.join(BASE2, "rerun-index.tsv"), "w", encoding="utf-8", newline="\n") as f:
    f.write("newindex\toldindex\tcase\treason\n")
    for k, i in enumerate(rerun):
        why = "redo" if i in done else "not-done"
        f.write("%d\t%d\t%s\t%s\n" % (k, i, names[i], why))
print("wrote", os.path.join(BASE2, "population.tsv"), "rows", len(rerun))
