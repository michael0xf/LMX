"""Inventory of lmx-dev/kernel-3/tests against tools/lmx_dev/acceptance_cases.tsv (finder, reading only).

One row per acceptance case. Marks are read from the test file text (heuristics, stated in TESTS-INTO-TEST.md):
- outcome: the expected exit column, grouped (pass 0, refused:N, end by signal/abort, C refusal, other number, composite)
- components: the test names kernel components (`components:` or a recipe) or is a program alone
- threads/mail/post: Thread, mail, post, endturn, Message names in the code
- files: opens or reads a file of the disk
- stdin/args: reads standard input or arguments
- reference: a reference text file read by the test (name, size in bytes if it exists)
- names: the kernel file or method its head comment names
"""
import os
import re
import csv
from collections import Counter

ROOT = r"C:\Nyasha_Planet\LMX"
TESTS = os.path.join(ROOT, "lmx-dev", "kernel-3", "tests")
TSV = os.path.join(ROOT, "tools", "lmx_dev", "acceptance_cases.tsv")
OUT = os.path.join(ROOT, "dev", "k3-work", "finder", "TESTS-ACCEPTANCE-INVENTORY.tsv")

THREAD = re.compile(r"\bThread\b|\bmail\b|\bpost\b|\bendturn\b|\bMessage\b|lmx_message|lmx_thread|\bthread\b")
FILES = re.compile(r"TestFile\\|Platform\\name\\environment|fopen|open\(|read_text|path_out_count|root_path|\.txt\"|\.lm2\"")
STDIN = re.compile(r"stdin|argv|arguments|Platform\\args|\bargs\b|argument")
REFERENCE = re.compile(r"\"(?:[\w./-]*reference[\w./-]*\.txt|[\w./-]*\.txt)\"")
COMPONENTS = re.compile(r"components:|recipe|sys\\check|Tool\\")
NAMES = re.compile(r"\b([a-z_]+\.lm2)\b|\bkernel/([a-z_]+\.lm2)\b|\b([A-Z][A-Za-z]+\\[a-z_]+)\b")


def outcome(v):
    v = v.strip()
    if v == "0":
        return "pass 0"
    if v.startswith("refused:"):
        return "refused:" + v.split(":")[1]
    if v == "abort":
        return "end by abort"
    if v == "cc:refused":
        return "refusal of the C compiler"
    if re.fullmatch(r"\d+", v):
        return "other number " + v
    if ":" in v:
        return "composite (" + v.split(":")[0] + ")"
    if v == "":
        return "(none)"
    return "other: " + v


rows = []
with open(TSV, encoding="utf-8") as fh:
    for line in fh:
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.rstrip("\n").split("\t")
        while len(parts) < 5:
            parts.append("")
        rows.append(parts)

counts = Counter()
marks = Counter()
named = 0
out_rows = []
for case, tfile, entry, exp, note in rows:
    path = os.path.join(TESTS, tfile)
    text = ""
    size = ""
    if os.path.exists(path):
        with open(path, encoding="utf-8", errors="replace") as fh:
            text = fh.read()
    else:
        text = ""
    oc = outcome(exp)
    counts[oc] += 1
    comp = "components" if COMPONENTS.search(text) else "program alone"
    thr = "yes" if THREAD.search(text) else "no"
    fil = "yes" if FILES.search(text) else "no"
    sti = "yes" if STDIN.search(text) else "no"
    refs = REFERENCE.findall(text)
    ref = ""
    if refs:
        r = refs[0].strip('"')
        rp = os.path.join(ROOT, r) if os.path.exists(os.path.join(ROOT, r)) else os.path.join(TESTS, os.path.basename(r))
        size = str(os.path.getsize(rp)) if os.path.exists(rp) else "missing"
        ref = f"{r} ({size} B)"
    head = "\n".join(text.split("\n")[:12])
    nm = []
    for m in NAMES.finditer(head):
        nm.append(next(g for g in m.groups() if g))
    nm = sorted(set(nm))
    if nm:
        named += 1
    marks[("components" if comp == "components" else "program alone")] += 1
    marks[("threads/mail/post: " + thr)] += 1
    marks[("files: " + fil)] += 1
    marks[("stdin/args: " + sti)] += 1
    marks[("reference file: " + ("yes" if ref else "no"))] += 1
    out_rows.append([case, tfile, entry, exp, oc, comp, thr, fil, sti, ref, "; ".join(nm[:4]), note[:160]])

with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
    w = csv.writer(fh, delimiter="\t", lineterminator="\n")
    w.writerow(["case", "test file", "entry", "expected", "outcome", "components", "threads/mail/post",
                "files", "stdin/args", "reference file", "kernel names in head comment", "note"])
    for r in out_rows:
        w.writerow(r)

print("acceptance cases:", len(rows))
print("by outcome:", dict(counts))
print("marks:", dict(marks))
print("cases whose head comment names kernel code:", named)
tests_files = [f for f in os.listdir(TESTS) if f.endswith(".lm2")]
accepted = set(r[1] for r in rows)
print("test .lm2 files:", len(tests_files), "not in acceptance:", len([f for f in tests_files if f not in accepted]))
