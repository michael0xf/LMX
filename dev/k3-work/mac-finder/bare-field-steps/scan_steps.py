"""Find steps and reassignments through each DATA bare-@ field (mac-finder, 27 Dec 2026). Run from the repo root: python3 dev/k3-work/mac-finder/bare-field-steps/scan_steps.py"""
import os, re, json, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scan_bare_fields as bf
from collections import Counter, defaultdict

decls = bf.main()
names = {d["name"] for d in decls}

# every scanned file (all four places), excluding the compiled LMX_Receivers.lmx
scan = []
for place, dirs, kind in bf.PLACES:
    for p in bf.files_for(dirs, kind):
        scan.append((place, p, kind))

STEP = re.compile(r"\\(\w+)\\(\w+)")
ASSIGN = re.compile(r"\\(\w+)\s*:=")
SKIP_IDX = re.compile(r"^(\s*\[[^\]]*\])*\s*")

steps = []      # (name, file, line, member, kind)
reassigns = []  # (name, file, line)
for place, p, kind in scan:
    lines, flags = bf.load(p, kind)
    for i, ln in enumerate(lines):
        if not flags[i]:
            continue
        s = ln.lstrip()
        if s.startswith("#"):
            continue
        for m in STEP.finditer(ln):
            head, member = m.group(1), m.group(2)
            if head not in names:
                continue
            after = ln[m.end():]
            rest = SKIP_IDX.sub("", after, count=1)
            if rest.startswith(":="):
                kind_s = "write"
            elif rest.startswith("("):
                kind_s = "call"
            else:
                kind_s = "read"
            steps.append((head, p, i + 1, member, kind_s))
        for m in ASSIGN.finditer(ln):
            if m.group(1) in names:
                reassigns.append((m.group(1), p, i + 1))

rel = lambda p: p.split("/LMX/")[-1]
by_name_steps = defaultdict(list)
for st in steps:
    by_name_steps[st[0]].append(st)
by_name_re = defaultdict(list)
for r in reassigns:
    by_name_re[r[0]].append(r)

rows = []
for d in decls:
    same = [s for s in by_name_steps[d["name"]] if s[1] == d["path"]]
    other = [s for s in by_name_steps[d["name"]] if s[1] != d["path"]]
    rr_same = [r for r in by_name_re[d["name"]] if r[1] == d["path"]]
    rr_other = [r for r in by_name_re[d["name"]] if r[1] != d["path"]]
    d["same"] = same; d["other"] = other
    d["re_same"] = rr_same; d["re_other"] = rr_other
    rows.append(d)

out = "/Users/mtk0xf/nyahska_planet/git/LMX/dev/k3-work/mac-finder/bare-field-steps"
os.makedirs(out, exist_ok=True)
with open(f"{out}/FIELDS.tsv", "w", encoding="utf-8") as f:
    f.write("place\tdecl_file\tdecl_line\tfield\tvalue_form\tsteps_same_file\tread\twrite\tcall\tsteps_other_files\treassign_same_file\treassign_other_files\tdecl_text\n")
    for d in rows:
        k = Counter(s[4] for s in d["same"])
        f.write("\t".join(map(str, [d["place"], rel(d["path"]), d["line"], d["name"], d["cat"],
            len(d["same"]), k["read"], k["write"], k["call"], len(d["other"]),
            len(d["re_same"]), len(d["re_other"]), d["text"].replace("\t", " ")])) + "\n")
with open(f"{out}/STEPS.tsv", "w", encoding="utf-8") as f:
    f.write("decl_file\tdecl_line\tfield\tstep_file\tstep_line\tkind\tmember\n")
    for d in rows:
        for s in d["same"]:
            f.write(f"{rel(d['path'])}\t{d['line']}\t{d['name']}\t{rel(s[1])}\t{s[2]}\t{s[4]}\t{s[3]}\n")
with open(f"{out}/REASSIGN-SAME-FILE.tsv", "w", encoding="utf-8") as f:
    f.write("decl_file\tdecl_line\tfield\treassign_file\treassign_line\n")
    for d in rows:
        for r in d["re_same"]:
            f.write(f"{rel(d['path'])}\t{d['line']}\t{d['name']}\t{rel(r[1])}\t{r[2]}\n")
with open(f"{out}/NAME-ONLY-STEPS-OTHER-FILES.tsv", "w", encoding="utf-8") as f:
    f.write("decl_file\tdecl_line\tfield\tstep_file\tstep_line\tkind\tmember\n")
    for d in rows:
        for s in d["other"]:
            f.write(f"{rel(d['path'])}\t{d['line']}\t{d['name']}\t{rel(s[1])}\t{s[2]}\t{s[4]}\t{s[3]}\n")


print("decls", len(rows))
for place in ["1-acceptance", "2-libraries", "3-kernel", "4-book-examples"]:
    R = [d for d in rows if d["place"] == place]
    withstep = [d for d in R if d["same"]]
    withstep_any = [d for d in R if d["same"] or d["other"]]
    k = Counter(s[4] for d in R for s in d["same"])
    print(place, "decls", len(R), "with same-file step", len(withstep), "with any step", len(withstep_any),
          "steps same", sum(len(d["same"]) for d in R), dict(k),
          "other-file steps", sum(len(d["other"]) for d in R),
          "reassigned same-file", sum(1 for d in R if d["re_same"]), "reassigned any", sum(1 for d in R if d["re_same"] or d["re_other"]))
print("ALL decls", len(rows), "same-file steps", sum(len(d["same"]) for d in rows))
print("ALL decls with same-file step", sum(1 for d in rows if d["same"]), "any step", sum(1 for d in rows if d["same"] or d["other"]),
      "reassigned same", sum(1 for d in rows if d["re_same"]), "reassigned any", sum(1 for d in rows if d["re_same"] or d["re_other"]))
print("by cat with same-file step:", Counter(d["cat"] for d in rows if d["same"]))
print("by cat all:", Counter(d["cat"] for d in rows))
