import csv, re
from collections import Counter, defaultdict
from pathlib import Path
HERE = Path("C:/Nyasha_Planet/LMX/dev/test_migration/haiku/part6")
NL = chr(10)
lines = (HERE / "cards.tsv").read_text(encoding="utf-8").split(NL)
header = lines[0].split(chr(9))
ix = {k: i for i, k in enumerate(header)}
rows = [l.split(chr(9)) for l in lines[1:] if l.strip()]
dec = {}
for d in sorted((HERE / "attempts").iterdir()):
    p = d / "decision.tsv"
    if p.exists():
        for r in csv.DictReader(open(p, encoding="utf-8"), delimiter=chr(9)):
            dec[(d.name, r["name"])] = r
def group(src, text):
    t = text
    if src == "card":
        m = re.match(r"(Q-[A-Z])", t)
        return "вопрос " + (m.group(1) if m else "?") + " (нет попытки в part6)"
    if re.search(r"правила 1–3|fn: не переписан|sub: не переписан", t):
        return "старая форма fn:/sub: осталась (правила 1–3)"
    if re.search(r"правило 13/20|private", t):
        return "старая форма private: (правила 13/20)"
    if re.search(r"правило 12|@: имя Тип", t):
        return "старая форма @: имя Тип (правило 12)"
    if re.search(r"call|:=:", t):
        return "вызов call: или :=: (правило 18/30)"
    if re.search(r"правило 18|data\|DATA вызова|путь data", t):
        return "путь data\ или DATA вызова (правило 18)"
    if re.search(r"правило 16|node|shared", t):
        return "node/shared (правило 16)"
    if re.search(r"правило 23", t):
        return "значения после тела (правило 23)"
    if re.search(r"правило 30", t):
        return "запуск над чужими DATA (правило 30)"
    if re.search(r"фаза|код|отказ|answered|run \d|build \d|база", t):
        return "отказ по коду, причина не локализована"
    return "прочее (см. маршрут)"
groups = Counter()
members = defaultdict(list)
notyet = []
for r in rows:
    if r[ix["class"]] != "B":
        continue
    name = Path(r[ix["path"]]).name
    key = (r[ix["batch"]], name)
    if key in dec:
        src, text = "dec", dec[key]["route"]
        att = HERE / "attempts" / key[0] / name
        base = Path("C:/Nyasha_Planet/LMX/selfbuild/tests/graph") / name
        eq = att.exists() and base.exists() and att.read_bytes() == base.read_bytes()
    else:
        src, text, eq = "card", r[ix["question"]], False
    g = group(src, text)
    groups[g] += 1
    members[g].append(key)
    if src == "card" or eq or re.search(r"не переписан|не переведен|не переведён|не переписано|не переделан|не переводилась", text):
        notyet.append(key)
print("B total", sum(groups.values()))
for g, n in groups.most_common():
    print(f"{n:4d}  {g}")
print("B without attempt by rules:", len(notyet))
import json
(HERE / "d70" / "groups70.json").write_text(json.dumps({"groups": groups, "members": {k: v for k, v in members.items()}, "notyet": notyet}, ensure_ascii=False, indent=1), encoding="utf-8")
