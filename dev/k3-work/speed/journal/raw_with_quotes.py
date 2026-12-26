# for each item of the raw draft: its anchor, title, journal file, the table's book sentence and whether that sentence stands in today's book. usage: raw_with_quotes.py SECTION
import csv, re, sys, pathlib
R = pathlib.Path(".")
F = R / "dev/k3-actors/fable/decisions"
def table(p): return list(csv.reader((R / p).open(encoding="utf-8", newline=""), delimiter="\t", quoting=csv.QUOTE_NONE))
rows = table("dev/k3-work/mac-finder/JOURNAL-DECISIONS-OLD-3.tsv")[1:]
amap = {r[1]: r[0] for r in table("dev/k3-actors/fable/decisions/RAW-MAP-20261226.tsv")[1:]}
text = (F / "RAW-DRAFT-20261226.md").read_text(encoding="utf-8")
books = {}
def has(path, q):
    if path not in books: books[path] = re.sub(r"[`*\[\]]|\(LMX_[^)]*\)", "", (R / path).read_text(encoding="utf-8"))
    return re.sub(r"[`*\[\]]|\(LMX_[^)]*\)", "", q)[:60] in books[path]
sec = None
for block in re.split(r"(?m)^(?=## |<a id=)", text):
    m = re.match(r"## (\d+)\.", block)
    if m: sec = m.group(1); continue
    m = re.match(r'<a id="([^"]+)"></a>\n### (.*)', block)
    if not m or sec != sys.argv[1]: continue
    a, title = m.group(1), m.group(2)
    f = amap.get(a, "?")
    cand = [r for r in rows if r[0] == f and r[4].strip() == title.strip()] or [r for r in rows if r[0] == f]
    where = cand[0][6] if cand else ""
    q = re.search(r"«(.*)»", where)
    p = re.search(r"((?:html|lmx-dev)/[\w./-]+?\.md):(\d+)", where)
    mark = "?" if not (q and p) else ("" if has(p.group(1), q.group(1)) else "GONE ")
    print(f"{a}\n  T {title}\n  Q {mark}{(p.group(1).split('/')[-1] + ':' + p.group(2)) if p else ''} {(q.group(1) if q else where)[:220]}")
