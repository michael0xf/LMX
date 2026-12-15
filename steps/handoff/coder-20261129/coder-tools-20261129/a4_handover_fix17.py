# Working tool of coder: the hand-over names the check of all the prepared prints against the outputs of the Graph tool of
# the base set (the numbers are read from the receipt) and the two tools of these checks. The same replacement in
# from_coder.md and p0mix-a4/HANDOVER-A4.md; every text must be found exactly once.
#   python -I a4_handover_fix17.py REPO
import io
import sys

repo = sys.argv[1]
A = repo + "/build2/coder-grammar-20261127/p0mix-a4/"
receipt = io.open(A + "probe/prepared-check/prepared-check.out", encoding="utf-8").read()
marks = [line for line in receipt.split("\n") if line.startswith("A4-PREPARED-CHECK: prints")]
if len(marks) != 1 or "A4-PREPARED-CHECK-END" not in receipt or not marks[0].endswith("| equal 18 | different 0"):
    raise SystemExit("A4-HANDOVER-FIX17-REFUSED: the receipt: %r" % marks)
print(marks[0])
FILES = [repo + "/from_coder.md", A + "HANDOVER-A4.md"]
PAIRS = [
    (
        u"  `p0mix-a4/probe/model-check/model-check.out`; `a4_py.py` — репетиция на наборе `coder-p0a303` (тогда последнем опубликованном)\n",
        u"  `p0mix-a4/probe/model-check/model-check.out`; все 18 подготовленных печатей сверены в 02:49 SP с выводом инструмента того же\n"
        u"  набора (`a4_prepared_check.py REPO`, расписка `p0mix-a4/probe/prepared-check/prepared-check.out`): часть графа 13 печатей\n"
        u"  `graph` (печать без последней строки) равна дампу `GRAPH-BEFORE…` простого `check` (у отвергнутой фикстуры обе пусты),\n"
        u"  5 печатей `parts … boundaries` равны чтению частями режима `p0` без строк раннего пути инструмента, CR свёрнуты;\n"
        u"  различий 0; `a4_py.py` — репетиция на наборе `coder-p0a303` (тогда последнем опубликованном)\n",
    ),
    (
        u"  `a4_apply.py`, `a4_apply_check.py`, `a4_patch_make.sh`, `a4_checks.sh`,",
        u"  `a4_apply.py`, `a4_apply_check.py`, `a4_patch_make.sh`, `a4_model_check.sh`, `a4_prepared_check.py`, `a4_checks.sh`,",
    ),
]
for path in FILES:
    text = io.open(path, encoding="utf-8", newline="").read()
    for old, new in PAIRS:
        if text.count(old) != 1:
            raise SystemExit("A4-HANDOVER-FIX17-REFUSED: %s: the text is found %d times: %r" % (path, text.count(old), old[:60]))
        text = text.replace(old, new)
    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("written %s" % path[-40:])
