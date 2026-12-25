import collections, glob, os, re
seen = collections.Counter(); forms = collections.Counter(); faults = collections.Counter(); texts = 0; written_paths = set(); all_paths = set()
for f in glob.glob("/tmp/k3-sonnet-census-corpus/*/census.out"):
    texts += 1; pending = None
    for line in open(f, encoding="utf-8", errors="replace"):
        line = line.rstrip("\n")
        if line.startswith("--stderr--"): break
        if line.startswith("form "): pending = line[5:]; continue
        if line.endswith(" written"): seen["written"] += 1; pending = None; continue
        m = re.match(r"^(.+) fault (\d+)$", line)
        if m:
            seen["fault " + m.group(2)] += 1
            if m.group(2) == "15": forms[re.sub(r"\s+", " ", pending or "?")[:70]] += 1
            pending = None
print("texts with census.out", texts, dict(seen))
for name, n in forms.most_common(14): print(n, name)
