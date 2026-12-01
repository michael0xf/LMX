import csv, re, sys
from collections import Counter, defaultdict
from pathlib import Path
HERE = Path("C:/Nyasha_Planet/LMX/dev/test_migration/haiku/part6")
NL = chr(10)
cards_path = HERE / "cards.tsv"
lines = cards_path.read_text(encoding="utf-8").split(NL)
header = lines[0].split(chr(9))
rows = [l.split(chr(9)) for l in lines[1:] if l.strip()]
assert all(len(r) == 9 for r in rows), "card row width"
ix = {k: i for i, k in enumerate(header)}
dec = {}
for d in sorted((HERE / "attempts").iterdir()):
    p = d / "decision.tsv"
    if p.exists():
        for r in csv.DictReader(open(p, encoding="utf-8"), delimiter=chr(9)):
            dec[(d.name, r["name"])] = r
fixed = []
for r in rows:
    name = Path(r[ix["path"]]).name
    key = (r[ix["batch"]], name)
    if key in dec and dec[key]["class"] != r[ix["class"]]:
        fixed.append((key, r[ix["class"]], dec[key]["class"]))
        r[ix["class"]] = dec[key]["class"]
if "--write" in sys.argv:
    out = [lines[0]] + [chr(9).join(r) for r in rows]
    cards_path.write_text(NL.join(out) + NL, encoding="utf-8", newline=NL)
print("class fixes from decisions:", fixed)
cls = Counter(r[ix["class"]] for r in rows)
print("total", len(rows), dict(cls))
reason = {}
for r in rows:
    name = Path(r[ix["path"]]).name
    key = (r[ix["batch"]], name)
    if r[ix["class"]] != "B":
        continue
    if key in dec:
        reason[key] = ("dec", dec[key]["route"], dec[key]["attempt"])
    else:
        reason[key] = ("card", r[ix["question"]], "")
BUCKETS = [
    ("правило 30 (call: или запуск над чужими DATA)", r"правило 30|call:|call\(|call "),
    ("правило 18 (путь data\ или DATA вызова)", r"правило 18|data\|DATA вызова|путь data"),
    ("правило 16 (node/shared)", r"правило 16|node|shared"),
    ("правило 21 (node в невыполненной ветви)", r"правило 21|невыполн"),
    ("правила 9/22 (корневой блок, записи)", r"правило 9|правила 9|правило 22|правило 12|правило 1|правило 2|правило 3"),
    ("правило 23 (значения после тела)", r"правило 23"),
    ("правило 36/41 (структура в коде, return)", r"правило 36|правило 41|правило 29"),
    ("отказ на код, причина не локализована", r"не локализ|не найд|код|отказ|answered|run \d|build \d|PASS"),
]
buckets = Counter()
bucket_rows = defaultdict(list)
not_made = []
for key, (src, text, att) in reason.items():
    b = None
    for label, pat in BUCKETS:
        if re.search(pat, text):
            b = label
            break
    if b is None:
        b = "прочее (см. маршрут)"
    buckets[b] += 1
    bucket_rows[b].append(key)
    base_eq = False
    p_att = HERE / "attempts" / key[0] / key[1]
    if src == "dec" and p_att.exists():
        base_p = Path("C:/Nyasha_Planet/LMX/selfbuild/tests/graph") / key[1]
        if base_p.exists() and p_att.read_bytes() == base_p.read_bytes():
            base_eq = True
    not_yet = (src == "card") or (not p_att.exists()) or base_eq or bool(re.search(r"не переписан|не переведен|не переведён|не переделан|не переписано|не переводилась|не делал", text))
    if not_yet:
        not_made.append((key, src, text[:110]))
print("B total", sum(buckets.values()))
for k, v in buckets.most_common():
    print(f"  {v:3d}  {k}")
print("B without attempt by rules:", len(not_made))
for x in not_made:
    print("  ", x[0][0], x[0][1], "|", x[1], "|", x[2][:90])
