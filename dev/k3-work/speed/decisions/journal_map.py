# candidates for `journal entry -> anchor of docs/DECISIONS.md`: finder's rows, the old draft anchors made of the file name, their renames and merges
import re, pathlib, collections
d = pathlib.Path("dev/k3-work/speed/decisions")
exec((d / "finder_items.py").read_text(encoding="utf-8"))
dec = pathlib.Path("docs/DECISIONS.md").read_text(encoding="utf-8")
have = set(re.findall(r'<a id="([^"]+)"', dec))
F = pathlib.Path("dev/k3-work/finder/JOURNAL-DECISIONS-NEW.tsv").read_text(encoding="utf-8").split("\n")
byrow = dict(MAP)
for sec, a, t, r, rows in ITEMS:
    for x in rows: byrow[x] = a
ren = {}
for n in range(1, 15):
    s = (d / ("S%02d.md" % n)).read_text(encoding="utf-8")
    for line in re.findall(r"(?m)^\*\*(?:Слиты|Переименованы).*$", s):
        ren.update(re.findall(r"`([^`]+)` → `([^`]+)`", line))
def final(a):
    for i in range(4):
        if a in have: return a
        a = ren.get(a, a)
    return None
keys = [l.split("\t") for l in pathlib.Path("dev/k3-work/helper/links/LINKS-ANCHORS-20261226-TABLE.tsv").read_text(encoding="utf-8").split("\n")[1:] if l]
for e, f in collections.OrderedDict(((r[4], r[5]), 1) for r in keys if r[7] == "keep"):
    c = [byrow[i + 1] for i, l in enumerate(F) if l.startswith(e + "\t") and i + 1 in byrow]
    stem = re.sub(r"^(q/)?(\d{4}-\d\d-\d\d-)?|\.md$", "", e)
    c += [x for x in (final(a) for a in ren | {a: a for a in have} if a == stem or re.fullmatch(re.escape(stem) + r"-\d+", a)) if x]
    print(e + f, "->", sorted(set(c)) or "?")
