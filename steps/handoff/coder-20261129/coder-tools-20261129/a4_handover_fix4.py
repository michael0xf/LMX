# Working tool of coder: the bullet «what is not part of the preparation» of the A4 section of the hand-over is replaced
# (two tools of A4 were derived from those of the follow-up and are not verified). The same replacement in from_coder.md
# and p0mix-a4/HANDOVER-A4.md; every text must be found exactly once.
#   python -I a4_handover_fix4.py REPO
import io
import sys

repo = sys.argv[1]
FILES = [repo + "/from_coder.md", repo + "/build2/coder-grammar-20261127/p0mix-a4/HANDOVER-A4.md"]
START = u"- **Не входит в подготовку:**"
OLD_END = u"образцу дополнения A2 (`fu_witness.py`, `fu_closure.py`, `fu_wide.sh`, `fu_witness_wide.py`).\n"
NEW = (
    u"- **Порождено из инструментов дополнения A2 и НЕ проверено:** `a4_wide.sh prepare|run` и `a4_witness_wide.py` (запись\n"
    u"  широких проверок в свидетельство `steps/witnesses/p0-graph-parts-20261129/notes.md` — имя предложено; база вердиктов\n"
    u"  набора графа — `stage-p0a2-fu-02/coder-p0a2f02-graph02`, связка — `graph-parts-p0a401`). **Не написаны:** генератор\n"
    u"  свидетельства A4 (`a4_witness.py` и его текст), `a4_closure.py`, абзац `steps/current.md` — по образцу дополнения A2\n"
    u"  (`fu_witness.py`, `fu_closure.py`, `fu_witness_text.md`).\n"
)
OLD_LIST = u"`a4_apply.py`, `a4_checks.sh`, `a4_graph.py`, `a4_mix.py`, `a4_py.py`, `a4_exec.sh`, `gdb_exec.py`."
NEW_LIST = u"`a4_apply.py`, `a4_checks.sh`, `a4_graph.py`, `a4_mix.py`, `a4_py.py`, `a4_exec.sh`, `gdb_exec.py`, `a4_wide.sh`,\n  `a4_witness_wide.py`."
for path in FILES:
    text = io.open(path, encoding="utf-8", newline="").read()
    a = text.find(START)
    b = text.find(OLD_END)
    if a < 0 or b < 0 or a >= b or text.count(START) != 1 or text.count(OLD_END) != 1:
        raise SystemExit("A4-HANDOVER-FIX4-REFUSED: %s: the markers are not found once (%d, %d)" % (path, a, b))
    text = text[:a] + NEW + text[b + len(OLD_END):]
    if text.count(OLD_LIST) != 1:
        raise SystemExit("A4-HANDOVER-FIX4-REFUSED: %s: the list is found %d times" % (path, text.count(OLD_LIST)))
    text = text.replace(OLD_LIST, NEW_LIST)
    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("written %s" % path[-40:])
