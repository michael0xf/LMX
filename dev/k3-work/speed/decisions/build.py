# builds a section of the decisions document from the raw draft: the new title (and rule) by anchor, merged repeats, dates and book links kept from the draft.
# usage: build.py SECTION TITLES.py OUT.md
import re, sys, pathlib
F = pathlib.Path("dev/k3-actors/fable/decisions")
text = (F / "RAW-DRAFT-20261226.md").read_text(encoding="utf-8")
items, sec, head = {}, None, {}
for block in re.split(r"(?m)^(?=## |<a id=)", text):
    m = re.match(r"## (\d+)\. (.*)", block)
    if m: sec = m.group(1); head[sec] = m.group(2).strip(); continue
    m = re.match(r'<a id="([^"]+)"></a>\n### (.*)', block)
    if not m: continue
    day = re.search(r"\*\*С какого дня\.\*\* (.*?)\.\s*$", block, re.M)
    book = re.search(r"\*\*В книге\.\*\* (.*)$", block, re.M)
    items[m.group(1)] = (sec, m.group(2), day.group(1) if day else "", book.group(1).strip() if book else "")
spec = {}
exec(pathlib.Path(sys.argv[2]).read_text(encoding="utf-8"), spec)
done, out = set(), ["## %s. %s" % (sys.argv[1], head[sys.argv[1]]), ""]
for a, title, rule, merged in spec["ITEMS"]:
    s, old, day, book = items[a]
    links = [book] + [items[b][3] for b in merged if items[b][3] and items[b][3] != book]
    out += ['<a id="%s"></a>' % a, "### " + title, ""]
    if rule: out.append("**Правило.** " + rule)
    out += ["**С какого дня.** %s." % day, "**В книге.** " + "; ".join(l.rstrip(".") for l in links if l) + ".", ""]
    done.update([a] + merged)
gone = spec.get("GONE", [])
done.update(a for a, _ in gone)
left = [a for a, v in items.items() if v[0] == sys.argv[1] and a not in done]
assert not left, ("not placed", left)
if spec.get("MOVED"):
    done.update(spec["MOVED"])
if gone:
    out += ["**Не идут в документ:**", ""] + ["- `%s` — %s" % g for g in gone] + [""]
merges = [(b, a) for a, t, r, m in spec["ITEMS"] for b in m]
if merges:
    out += ["**Слиты (для карты ссылок):** " + ", ".join("`%s` → `%s`" % x for x in merges) + ".", ""]
pathlib.Path(sys.argv[3]).write_text("\n".join(out), encoding="utf-8", newline="\n")
print("items", len(spec["ITEMS"]), "merged", len(merges), "out", len(gone))
