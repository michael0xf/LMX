# Working tool of coder: the hand-over text about the third gdb run is made exact (the expectation for the candidate is
# separated from what was observed on the tool of the base set, where this mode does not exist). The same replacement
# in from_coder.md and p0mix-a4/HANDOVER-A4.md; the text must be found exactly once.
#   python -I a4_handover_fix9.py REPO
import io
import sys

repo = sys.argv[1]
FILES = [repo + "/from_coder.md", repo + "/build2/coder-grammar-20261127/p0mix-a4/HANDOVER-A4.md"]
OLD = (
    u"      входит) — (2.4); третий прогон `check-parts` (`check FILE parts lines`) добавлен в `a4_exec.sh` в 02:27 SP: те же\n"
    u"      девять входов — 0 (расписка `exec-check-parts.log`; генератор свидетельства её пока только видит, не сверяет).\n"
    u"      Затем свидетельство: `python -I a4_witness.py REPO a4_witness_text.md\n"
)
NEW = (
    u"      входит) — (2.4). Третий прогон `check-parts` (`check FILE parts lines`) добавлен в `a4_exec.sh` в 02:26 SP.\n"
    u"      Ожидание для кандидата: те же девять входов — 0, построитель больше нуля, выход 0. На инструменте базового\n"
    u"      набора этого режима нет (расписка `probe/exec-local-2/`: употребление, выход 1, построитель 0, строка\n"
    u"      самопроверки о коде выхода не сошлась) — прогон там репетирует только схему. Генератор свидетельства эту\n"
    u"      расписку пока не сверяет. Затем свидетельство: `python -I a4_witness.py REPO a4_witness_text.md\n"
)
for path in FILES:
    text = io.open(path, encoding="utf-8", newline="").read()
    if text.count(OLD) != 1:
        raise SystemExit("A4-HANDOVER-FIX9-REFUSED: %s: the text is found %d times" % (path, text.count(OLD)))
    io.open(path, "w", encoding="utf-8", newline="").write(text.replace(OLD, NEW))
    print("written %s" % path[-40:])
