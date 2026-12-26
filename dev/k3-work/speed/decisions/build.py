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
INTO = {'length-counts-every-cell': 'length-counts-every-cell', 'one-prefix-argument-in-square-brackets': 'one-prefix-argument-in-square', 'step-by-name-by-the-address-of-the-name-2': 'step-by-name-native', 'step-by-name-by-the-address-of-the-name-5': 'names-lie-with-the-graph', 'step-by-name-by-the-address-of-the-name-3': 'read-type-is-stated-by-position', 'step-by-name-by-the-address-of-the-name-4': 'read-type-is-stated-by-position', 'until-like-end': 'until-else-neighbours', 'label-is-a-head-over-a-loop': 'label-head-over-region', 'label-is-a-head-over-a-loop-2': 'until-else-neighbours', 'step-by-name-by-the-address-of-the-name': 'validation-is-test', 'test-is-a-check-stored-in-the-graph': 'validation-is-test'}
spec = {}
exec(pathlib.Path(sys.argv[2]).read_text(encoding="utf-8"), spec)
done, out = set(), ["## %s. %s" % (sys.argv[1], head[sys.argv[1]]), ""]
for a, title, rule, merged in spec["ITEMS"]:
    s, old, day, book = items[a]
    links = [book] + [items[b][3] for b in merged if items[b][3] and items[b][3] != book]
    out += ['<a id="%s"></a>' % spec.get("RENAME", {}).get(a, a), "### " + title, ""]
    if rule: out.append("**Правило.** " + rule)
    out += ["**С какого дня.** %s." % day, "**В книге.** " + "; ".join(l.rstrip(".") for l in links if l) + ".", ""]
    done.update([a] + merged)
# fable_pc's own items of 25-26 December for this section, as they stand
extra, on = [], False
for line in (F / "ITEMS-25-26-DEC.md").read_text(encoding="utf-8").splitlines():
    m = re.match(r"## (\d+)\.", line)
    if m: on = m.group(1) == sys.argv[1]; continue
    if line.startswith("## "): on = False
    if on: extra.append(line)
while extra and not extra[0].strip(): extra.pop(0)
if extra: out += extra + ([""] if extra[-1].strip() else [])
for block in spec.get("APPEND", []):
    out += block.rstrip().split("\n") + [""]
gone = [(a, why) for a, why in spec.get("GONE", []) if a not in INTO]
into = [(a, INTO[a]) for a, why in spec.get("GONE", []) if a in INTO]
done.update(a for a, _ in into)
done.update(a for a, _ in gone)
done.update(spec.get("MOVED", []))
left = [a for a, v in items.items() if v[0] == sys.argv[1] and a not in done]
assert not left, ("not placed", left)
if gone:
    out += ["**Не идут в документ:**", ""] + ["- `%s` — %s" % g for g in gone] + [""]
ren = spec.get("RENAME", {})
merges = [(x, ren.get(a, a)) for a, t, r, m in spec["ITEMS"] for x in m] + into
if merges:
    out += ["**Слиты (для карты ссылок):** " + ", ".join("`%s` → `%s`" % x for x in merges) + ".", ""]
if ren:
    out += ["**Переименованы (для карты ссылок):** " + ", ".join("`%s` → `%s`" % x for x in ren.items()) + ".", ""]
pathlib.Path(sys.argv[3]).write_text("\n".join(out), encoding="utf-8", newline="\n")
print("items", len(spec["ITEMS"]), "merged", len(merges), "out", len(gone))
