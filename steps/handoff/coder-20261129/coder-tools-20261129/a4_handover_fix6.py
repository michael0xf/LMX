# Working tool of coder: the A4 section of the hand-over names the draft of the A4 closure script (written before the
# pause, never run). The same replacement in from_coder.md and p0mix-a4/HANDOVER-A4.md; the text must be found once.
#   python -I a4_handover_fix6.py REPO
import io
import sys

repo = sys.argv[1]
FILES = [repo + "/from_coder.md", repo + "/build2/coder-grammar-20261127/p0mix-a4/HANDOVER-A4.md"]
OLD = u"**Не написаны:** `a4_closure.py`, абзац `steps/current.md`.\n"
NEW = (
    u"**Тот же черновик, никогда не запускался:** `a4_closure.py` (связка `graph-parts-p0a401`; числа описания читает из\n"
    u"  расписок среза). **Не написан:** абзац `steps/current.md` (по образцу абзаца дополнения A2).\n"
)
for path in FILES:
    text = io.open(path, encoding="utf-8", newline="").read()
    if text.count(OLD) != 1:
        raise SystemExit("A4-HANDOVER-FIX6-REFUSED: %s: the text is found %d times" % (path, text.count(OLD)))
    io.open(path, "w", encoding="utf-8", newline="").write(text.replace(OLD, NEW))
    print("written %s" % path[-40:])
