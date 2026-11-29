import csv, sys
from pathlib import Path
HERE = Path("C:/Nyasha_Planet/LMX/dev/test_migration/haiku/part6/d71")
P = HERE / "decisions71.tsv"
COLS = ["name", "batch", "base", "attempt", "values", "class", "route", "example"]
def load():
    if not P.exists():
        return {}
    return {r["name"]: r for r in csv.DictReader(P.open(encoding="utf-8"), delimiter=chr(9))}
def save(d):
    with P.open("w", encoding="utf-8", newline="\n") as f:
        f.write(chr(9).join(COLS) + "\n")
        for k in sorted(d):
            f.write(chr(9).join(d[k][c] for c in COLS) + "\n")
def put(name, batch, base, attempt, values, cls, route, example):
    d = load()
    for v in (name, batch, base, attempt, values, cls, route, example):
        assert chr(9) not in v and chr(10) not in v and chr(13) not in v, name
    d[name] = dict(zip(COLS, [name, batch, base, attempt, values, cls, route, example]))
    save(d)
    print("recorded", name, cls)
if __name__ == "__main__":
    put("private_binding.lm3", "g3", "PASS", "run/exit 0 PASS", "2110, 2110, 10, 2010 совпали с .expected", "A",
        "правило 13/20: обёртка private снята, действующая часть перенесена в области (значения совпали)", "-")
