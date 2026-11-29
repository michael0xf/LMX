import csv
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import valcmp
GRAPH = Path("C:/Nyasha_Planet/LMX/selfbuild/tests/graph")
cards_path = Path("cards.tsv")
crows = list(csv.reader(cards_path.open(encoding="utf-8"), delimiter="\t"))
ch, cb = crows[0], crows[1:]
idx = {k: i for i, k in enumerate(ch)}
by_name = {Path(r[0]).name: r for r in cb}
D_REASON = "история снятой формы (правило 41): терминальный return на уровне заголовка fn/sub; перевод в область его убирает (-48)"
notes = {}
for b in ["g3", "g4", "g5", "g6", "g7", "g8", "g9"]:
    for r in csv.DictReader(open(Path("attempts") / b / "decision.tsv", encoding="utf-8"), delimiter="\t"):
        name, cls = r["name"], r["class"]
        card = by_name.get(name)
        if card is None:
            continue
        card[idx["class"]] = cls
        if cls == "A":
            base = (GRAPH / name)
            head = ""
            if base.exists():
                head = next((l for l in base.read_text(encoding="utf-8").split("\n") if l.startswith("#")), "")
            exp = GRAPH / (Path(name).stem + ".expected")
            if exp.exists():
                recs = valcmp.records(exp.read_text(encoding="utf-8"))
                fields = ", ".join(f"{k}({','.join(f for f,_ in v)})" for k, v in recs.items() if v)
                keep = f"осталось: значения совпали с .expected: {fields}" if fields else "осталось: выход 0 PASS"
            else:
                keep = "осталось: выход 0 PASS (нет .expected)"
            card[idx["question"]] = "проверял: " + head.lstrip("# ")[:180] + " | " + keep
        elif cls == "D":
            card[idx["question"]] = D_REASON
with cards_path.open("w", encoding="utf-8", newline="\n") as f:
    f.write("\t".join(ch) + "\n")
    for r in cb:
        f.write("\t".join(r) + "\n")
print("cards updated")
