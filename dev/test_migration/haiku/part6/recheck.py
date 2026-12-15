import csv
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import decide6
bad = 0
for b in ["g3", "g4", "g5", "g6", "g7", "g8"]:
    path = Path("attempts") / b / "decision.tsv"
    for r in csv.DictReader(path.open(encoding="utf-8"), delimiter="\t"):
        if r["class"] not in ("A", "C"):
            continue
        att = Path("attempts") / b / r["name"]
        if not att.exists():
            print(b, r["name"], "MISSING attempt"); bad += 1; continue
        hits = decide6.old_forms(att.read_text(encoding="utf-8"))
        if hits:
            bad += 1
            print(b, r["name"], r["class"], "->", hits[0][0], "line", hits[0][2], hits[0][3][:80])
print("rows with old forms among A/C:", bad)
