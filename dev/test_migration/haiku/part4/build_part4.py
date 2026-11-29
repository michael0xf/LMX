"""Part 4 (tests/doc_examples/src): forms the counters do not see, as questions; one card per file (class B: not rewritten,
the question is asked). Synchronised texts come from docs/spec via Codex, so no text is prepared here.

Writes:
  part4/cards-part4.tsv     one row per source (491), LF, batch "p4"
  part4/forms-counts.tsv    counts of each form by file and by line (base commit 2b3f59f0a)
Reads the base commit with `git show` and `git ls-tree` only.
Usage: python -I -B build_part4.py
"""
import csv
import hashlib
import re
import subprocess
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rule43 import rule43_lines, rule43_note, write_tsv

REPO = Path("C:/Nyasha_Planet/LMX")
BASE = "2b3f59f0a"
HERE = Path(__file__).resolve().parent
SRC = "tests/doc_examples/src"

FORMS = [
    ("typed_head", r"^\s*@: [A-Za-z_]+ [A-Za-z_.]+", "Q-P4-1"),
    ("dynamic", r"\bdynamic:", "Q-P4-2"),
    ("end_name", r"^\s*end: ", "Q-P4-3"),
    ("node_path", r"\bnode\\", "Q-P4-4"),
    ("merge", r"\bmerge\(", "Q-P4-5"),
    ("qualifier", r"\b(independent|immutable):", "Q-P4-5"),
    ("const", r"\bconst:", "Q-P4-6"),  # -25: anywhere in the line; grep finds 32 lines (merge(... (const: ...)) too)
    ("throws", r"^\s*throws:", "Q-P4-7"),
    ("assign", r":= ", "Q-P4-8"),
]
QUESTIONS = {
    "Q-P4-1": "typed head @: имя Тип: форма правила 12 или действующая в lm3",
    "Q-P4-2": "dynamic: объявление — действующая форма или снятая (правило 17)",
    "Q-P4-3": "end: имя: закрытие действующего заголовка или снятой формы (правило 14)",
    "Q-P4-4": "node\\ в примерах: правило 21 (node в перенесённом теле)",
    "Q-P4-5": "merge( и квалификаторы: правило 27 в R0 и норма квалификации",
    "Q-P4-6": "const: в примерах: правило 9 (одна область на объявление)",
    "Q-P4-7": "throws: остаётся в CODE (правило 4), вопроса нет — подтвердить",
    "Q-P4-8": ":= в примерах: правило 11, вопроса нет — подтвердить",
}


def gbytes(path):
    return subprocess.run(["git", "-C", str(REPO), "show", f"{BASE}:{path}"], capture_output=True, check=True).stdout


def files():
    out = subprocess.run(["git", "-C", str(REPO), "ls-tree", "-r", "--name-only", BASE, SRC],
                         capture_output=True, check=True).stdout.decode("utf-8").split("\n")
    return [f for f in out if f]


def main():
    cards = []
    totals = Counter()
    file_rows = []
    rule43_rows = []
    for path in files():
        data = gbytes(path)
        text = data.decode("utf-8", errors="replace")
        counts = {}
        for name, pat, _q in FORMS:
            n = len(re.findall(pat, text, re.M))
            counts[name] = n
            totals[name] += n
        r43 = rule43_lines(text.split(chr(10)))
        for ln, name, typ, used in r43:
            rule43_rows.append((path, ln, name, typ, used))
        present = [name for name, _p, _q in FORMS if counts[name]]
        qs = sorted({q for name, _p, q in FORMS if counts[name]})
        forms = "; ".join(f"{name} {counts[name]}" for name in present) or "—"
        cards.append({
            "path": path,
            "base_sha256": hashlib.sha256(data).hexdigest(),
            "registration": "tests/doc_examples (документы docs/spec; синхронизирует Codex)",
            "expected": "—",
            "forms": forms,
            "class": "B",
            "area_names": "—",
            "question": (", ".join(qs) if qs else "нет форм из списка") + rule43_note(r43),
            "batch": "p4",
        })
        file_rows.append((path, counts))
    cols = ["path", "base_sha256", "registration", "expected", "forms", "class", "area_names", "question", "batch"]
    with (HERE / "cards-part4.tsv").open("w", encoding="utf-8", newline="\n") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(cards)
    with (HERE / "forms-counts.tsv").open("w", encoding="utf-8", newline="\n") as fh:
        names = [n for n, _p, _q in FORMS]
        fh.write("file\t" + "\t".join(names) + "\n")
        for path, counts in file_rows:
            fh.write(path + "\t" + "\t".join(str(counts[n]) for n in names) + "\n")
    write_tsv(rule43_rows, HERE / "rule43-typed-heads.tsv")
    print("cards", len(cards), "rule43 lines", len(rule43_rows))
    for name, _p, q in FORMS:
        nfiles = sum(1 for _path, c in file_rows if c[name])
        print(f"{name}: lines {totals[name]} files {nfiles} ({q})")


if __name__ == "__main__":
    main()
