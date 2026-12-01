# Working tool of coder: the A4 section of the hand-over names the draft of the A4 witness generator (written before the
# pause, never run). The same replacement in from_coder.md and p0mix-a4/HANDOVER-A4.md; the markers must be found once.
#   python -I a4_handover_fix5.py REPO
import io
import sys

repo = sys.argv[1]
FILES = [repo + "/from_coder.md", repo + "/build2/coder-grammar-20261127/p0mix-a4/HANDOVER-A4.md"]
START = u"**Не написаны:** генератор"
OLD_END = u"(`fu_witness.py`, `fu_closure.py`, `fu_witness_text.md`).\n"
NEW = (
    u"**Черновик, никогда не запускался:** генератор свидетельства `a4_witness.py` и его текст\n"
    u"  `a4_witness_text.md` (написаны до паузы по образцу `fu_witness.py`, который выполнялся; токены текста и генератора\n"
    u"  сверены `token_check.py`; ожидания строк — из форматов вывода сценариев; при отказе генератора читать расписку и\n"
    u"  править ожидание по правилу, не по прогону; среди ожиданий: набор 715 случаев — 13 со свойством `graph`, 5 с\n"
    u"  наблюдением; корпус по источникам 1926 чтения). **Не написаны:** `a4_closure.py`, абзац `steps/current.md`.\n"
)
for path in FILES:
    text = io.open(path, encoding="utf-8", newline="").read()
    a = text.find(START)
    b = text.find(OLD_END)
    if a < 0 or b < 0 or a >= b or text.count(START) != 1 or text.count(OLD_END) != 1:
        raise SystemExit("A4-HANDOVER-FIX5-REFUSED: %s: the markers are not found once (%d, %d)" % (path, a, b))
    text = text[:a] + NEW + text[b + len(OLD_END):]
    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("written %s" % path[-40:])
