# Working tool of coder: the hand-over text about the gdb variant for the reading in parts is corrected (the third run
# was added to a4_exec.sh after the draft text said it was not written). In from_coder.md and p0mix-a4/HANDOVER-A4.md;
# the text must be found exactly once.
#   python -I a4_handover_fix8.py REPO
import io
import sys

repo = sys.argv[1]
FILES = [repo + "/from_coder.md", repo + "/build2/coder-grammar-20261127/p0mix-a4/HANDOVER-A4.md"]
OLD = (
    u"      входит) — (2.4). Вариант для чтения частями (`check FILE parts lines` под gdb) в `a4_exec.sh` не написан: заменить\n"
    u"      в нём слово `run` этим режимом. Затем свидетельство: `python -I a4_witness.py REPO a4_witness_text.md\n"
)
NEW = (
    u"      входит) — (2.4); третий прогон `check-parts` (`check FILE parts lines`) добавлен в `a4_exec.sh` в 02:27 SP: те же\n"
    u"      девять входов — 0 (расписка `exec-check-parts.log`; генератор свидетельства её пока только видит, не сверяет).\n"
    u"      Затем свидетельство: `python -I a4_witness.py REPO a4_witness_text.md\n"
)
for path in FILES:
    text = io.open(path, encoding="utf-8", newline="").read()
    if text.count(OLD) != 1:
        raise SystemExit("A4-HANDOVER-FIX8-REFUSED: %s: the text is found %d times" % (path, text.count(OLD)))
    io.open(path, "w", encoding="utf-8", newline="").write(text.replace(OLD, NEW))
    print("written %s" % path[-40:])
