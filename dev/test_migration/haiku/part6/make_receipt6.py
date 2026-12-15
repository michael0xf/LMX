"""Receipt for one part 6 batch after the -38 procedure (decide6.py output).

Copies class A attempts into batches/<batch>/ (only class A goes there), keeps class C and B attempts under attempts/<batch>/,
writes receipt-<batch>.md with the decision of each text, counts, the number of B without an attempt (must be 0), SHA-256.
Usage: python -I -B make_receipt6.py <batch>
"""
import csv
import hashlib
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
HAIKU = HERE.parent


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    batch = sys.argv[1]
    att = HERE / "attempts" / batch
    rows = list(csv.DictReader(open(att / "decision.tsv", encoding="utf-8"), delimiter="\t"))
    cards = {Path(r["path"]).name: r for r in csv.DictReader(open(HERE / "cards.tsv", encoding="utf-8"), delimiter="\t") if r["batch"] == batch}
    counts = {k: sum(1 for r in rows if r["class"] == k) for k in "ABC"}
    b_without_attempt = sum(1 for r in rows if r["class"] == "B" and not (att / r["name"]).exists())
    lines = [
        f"# Расписка Haiku: part 6, партия {batch} (SONNET-HAIKU-TESTMIG-20261129-38)",
        "",
        f"Итог: A {counts['A']}, B {counts['B']}, C {counts['C']}; B без попытки: {b_without_attempt}.",
        "Процедура: база (run_texts --exit 0 --graph), переписывание conv6.py по правилам 1–3, 6, 9, 12, 16, 22,",
        "попытка (run_texts --graph), поиск старых форм в попытке, сверка значений именованных записей с .expected.",
        "Значения сверяются по полям именованных записей (valcmp.py), структурные отличия области не сверяются.",
        "",
        "| исходник | база | попытка | значения | класс | маршрут (правило) | первая строка старой формы или код |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for r in rows:
        lines.append(f"| {r['name']} | {r['base']} | {r['attempt']} | {r['values']} | {r['class']} | {r['route']} | {r['minimal_example']} |")
    lines += ["", "## Классы A в batches", ""]
    batch_dir = HAIKU / "batches" / batch
    keep = {r["name"] for r in rows if r["class"] == "A"}
    for stale in (batch_dir / "selfbuild/tests/graph").glob("*"):
        if stale.is_file() and stale.name not in keep:
            stale.unlink()
    for r in rows:
        if r["class"] == "A":
            src = att / r["name"]
            dst = batch_dir / "selfbuild/tests/graph" / r["name"]
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dst)
            lines.append(f"- {sha(dst)}  batches/{batch}/selfbuild/tests/graph/{r['name']}")
    lines += ["", "## Контроли класса C", ""]
    for r in rows:
        if r["class"] == "C":
            stem = Path(r["name"]).stem
            ctrl = sorted(p.name for p in att.glob(stem + ".control.*"))
            lines.append(f"- {r['name']}: " + (", ".join(ctrl) + " (см. маршрут)" if ctrl else "контроль не написан (класс C открыт)"))
    lines.append("")
    lines += ["## Попытки (SHA-256)", ""]
    for r in rows:
        p = att / r["name"]
        if p.exists():
            lines.append(f"- {sha(p)}  part6/attempts/{batch}/{r['name']}  (класс {r['class']})")
    lines.append(f"- {sha(att / 'decision.tsv')}  part6/attempts/{batch}/decision.tsv")
    text = "\n".join(lines) + "\n"
    out = HERE / f"receipt-{batch}.md"
    out.write_text(text, encoding="utf-8", newline="\n")
    print("counts", counts, "B without attempt", b_without_attempt)
    print("receipt sha256", sha(out))


if __name__ == "__main__":
    main()
