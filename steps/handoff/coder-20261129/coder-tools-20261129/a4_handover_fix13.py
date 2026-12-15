# Working tool of coder: the hand-over names the rehearsal of the applier of the A4 cases (a scratch export of the corpus
# from HEAD, never the tree) and its checker. The same replacement in from_coder.md and p0mix-a4/HANDOVER-A4.md; every
# text must be found exactly once.
#   python -I a4_handover_fix13.py REPO
import io
import sys

repo = sys.argv[1]
FILES = [repo + "/from_coder.md", repo + "/build2/coder-grammar-20261127/p0mix-a4/HANDOVER-A4.md"]
PAIRS = [
    (
        u"  2. `python -I a4_apply.py REPO` (случаи из `prepared/` в `tests/parser/current`; ожидания 697 → 715)\n",
        u"  2. `python -I a4_apply.py REPO` (случаи из `prepared/` в `tests/parser/current`; ожидания 697 → 715; на экспорте корпуса\n"
        u"     из HEAD инструмент репетирован — см. «Что проверено, а что нет»)\n",
    ),
    (
        u"  `a4_controls.py` — вывод случаев (18 записей, проблем 0); `a4_py.py` — репетиция на наборе `coder-p0a303` (тогда последнем опубликованном)\n",
        u"  `a4_controls.py` — вывод случаев (18 записей, проблем 0); `a4_apply.py` — репетиция в 02:35 SP на экспорте корпуса из HEAD\n"
        u"  (`git archive`, не на дереве; сверка `a4_apply_check.py REPO TREE`: 25 файлов, 18 записей, 697 → 715, повторный запуск\n"
        u"  добавляет 0, записи до A4 и их текст не меняются, 13 со свойством `graph`, 5 с `boundaries`; расписка\n"
        u"  `p0mix-a4/probe/apply-rehearsal/`); `a4_py.py` — репетиция на наборе `coder-p0a303` (тогда последнем опубликованном)\n",
    ),
    (
        u"  `a4_apply.py`, `a4_checks.sh`, `a4_graph.py`, `a4_mix.py`, `a4_py.py`, `a4_exec.sh`, `gdb_exec.py`, `a4_wide.sh`,\n",
        u"  `a4_apply.py`, `a4_apply_check.py`, `a4_checks.sh`, `a4_graph.py`, `a4_mix.py`, `a4_py.py`, `a4_exec.sh`, `gdb_exec.py`, `a4_wide.sh`,\n",
    ),
]
for path in FILES:
    text = io.open(path, encoding="utf-8", newline="").read()
    for old, new in PAIRS:
        if text.count(old) != 1:
            raise SystemExit("A4-HANDOVER-FIX13-REFUSED: %s: the text is found %d times: %r" % (path, text.count(old), old[:70]))
        text = text.replace(old, new)
    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("written %s" % path[-40:])
