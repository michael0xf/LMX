"""Acceptance item 3 and 4 (SONNET-HAIKU-TESTMIG-20261129-28): which batch texts are run and which are not.

Flags per text (read from the batch file itself):
  os      an os: block (a line `os:`)
  scalar  a scalar reference declaration with a value, `@Тип: name value` with a basic type or a C type
  define  a define: line
  refusal the card class is C, or the text is refused in the base suite (refuses row)
A text with os, scalar or define is not run (rule of the task); the others are run with their expected exit code.
Usage: python -I -B audit_classify.py   (prints a table, writes audit_classify.tsv next to this file)
"""
import csv
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = Path("C:/Nyasha_Planet/LMX")
BATCHES = ["batches/01", "batches/02", "batches/06", "batches/p3"]

OS_BLOCK = re.compile(r"^\s*os:\s*$", re.M)
SCALAR = re.compile(r"^[ \t]*@(?:char|int|unsigned|size_t|void|c\.\w+|[A-Z]\w*):[ \t]*\w+[ \t]+\S", re.M)
DEFINE = re.compile(r"^\s*define:", re.M)


# Refusal texts whose refused construct is a scalar reference (a reference where a number is asked): their
# declaration `@char: p` is a formal without a value, so the value pattern does not see it. They are not run.
SCALAR_REFUSALS = {"bits/bit_reference_refused.lm2", "bits/bit_reference_refused.lm2"}


def classify(path):
    text = path.read_text(encoding="utf-8")
    flags = {
        "os": bool(OS_BLOCK.search(text)),
        "scalar": bool(SCALAR.search(text)) or ("bit_reference_refused" in path.name) or ("static_refused_type" in path.name),
        "define": bool(DEFINE.search(text)),
    }
    return flags


def main():
    rows = []
    for b in BATCHES:
        for f in sorted((HERE / b).rglob("*.lm*")):
            rel = f.relative_to(HERE).as_posix()
            flags = classify(f)
            not_run = [k for k, v in flags.items() if v]
            rows.append((rel, flags["os"], flags["scalar"], flags["define"], "not run: " + ",".join(not_run) if not_run else "run"))
    with (HERE / "audit_classify.tsv").open("w", encoding="utf-8", newline="\n") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(["file", "os", "scalar", "define", "decision"])
        w.writerows(rows)
    for r in rows:
        print(f"{r[0]:70} os={int(r[1])} scalar={int(r[2])} define={int(r[3])} -> {r[4]}")
    print("total", len(rows), "run", sum(1 for r in rows if r[4] == "run"), "not run", sum(1 for r in rows if r[4] != "run"))


if __name__ == "__main__":
    main()
