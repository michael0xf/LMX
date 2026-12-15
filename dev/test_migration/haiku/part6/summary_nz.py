import csv, collections, re
from pathlib import Path
cards = list(csv.DictReader(open("cards.tsv", encoding="utf-8"), delimiter=chr(9)))
dec = {}
for b in ["g3","g4","g5","g6","g7","g8","g9","g10"]:
    for r in csv.DictReader(open(Path("attempts")/b/"decision.tsv", encoding="utf-8"), delimiter=chr(9)):
        dec[r["name"]] = (b, r["class"] or "?", r["route"] or "", r["minimal_example"] or "")
def group(route):
    r = route.lower()
    if "история" in r: return "D: история (правило 41)"
    if "правило 23" in r or "observed" in r and "контроль" in r: return "правило 23 (Observed)"
    if "data" in r and ("не переписана" in r or "data\\" in r or "main\data" in r): return "старая форма data\ не переписана (правило 18), открыто"
    if "правило 18" in r: return "правило 18 (путь, индекс, слот)"
    if "правило 22" in r or "правило 9/22" in r or "правило 9/27" in r or "правило 9" in r: return "правило 9/22/27 (запись Name:, корень)"
    if "правило 12" in r: return "правило 12 (тип в записи)"
    if "правило 16" in r and "коллиз" in r: return "правило 16: коллизия имени"
    if "правило 16" in r or "rule 16" in r: return "правило 16/21 (node/shared)"
    if "правило 20" in r: return "правило 20 (private)"
    if "правило 1" in r or "fn" in r: return "правила 1–3 (fn:/sub:)"
    if "не локализован" in r or "код/фаза" in r or "код 3" in r or "код 4" in r or "код 5" in r: return "код/фаза не локализован (открыто)"
    return "прочее: " + route[:60]
cls_tot = collections.Counter()
bgroups = collections.Counter()
lines = []
for name, (b, c, route, ex) in sorted(dec.items(), key=lambda x: (x[1][0], x[0])):
    cls_tot[c] += 1
    if c == "B":
        bgroups[group(route)] += 1
lines.append("# Сводка Haiku по части graph n–z (SONNET-HAIKU-TESTMIG-20261129-52)")
lines.append("")
lines.append("Карточки всего: %d. Решения по партиям g3–g10: %d строк. Партии g1, g2: только расписки (A 0, B 31, C 9)." % (len(cards), len(dec)))
lines.append("")
lines.append("| класс | число (g3–g10) |")
lines.append("| --- | --- |")
for k in ["A","B","C","D","?"]:
    lines.append("| %s | %d |" % (k, cls_tot.get(k, 0)))
lines.append("")
lines.append("## B по маршрутам")
lines.append("")
for k, v in bgroups.most_common():
    lines.append("- %s: %d" % (k, v))
lines.append("")
lines.append("## C (контроли)")
lines.append("")
for name, (b, c, route, ex) in sorted(dec.items(), key=lambda x: (x[1][0], x[0])):
    if c == "C":
        lines.append("- %s (%s): %s" % (name, b, route[:140]))
lines.append("")
lines.append("## A")
lines.append("")
for name, (b, c, route, ex) in sorted(dec.items(), key=lambda x: (x[1][0], x[0])):
    if c == "A":
        lines.append("- %s (%s)" % (name, b))
lines.append("")
lines.append("## D (история)")
lines.append("")
for name, (b, c, route, ex) in sorted(dec.items(), key=lambda x: (x[1][0], x[0])):
    if c == "D":
        lines.append("- %s (%s)" % (name, b))
Path("summary_nz.md").write_text(chr(10).join(lines) + chr(10), encoding="utf-8", newline=chr(10))
print("classes g3-g10:", dict(cls_tot))
print("B groups:")
for k, v in bgroups.most_common(): print(" ", v, k)
