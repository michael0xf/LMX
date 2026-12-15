# Working tool of coder: the hand-over names two facts verified before the pause: the count 1926 of the corpus by its
# sources is read from the expectations before A4 by the rule (a3_counts.py), and a4_checks.sh was read for A4 (only
# the wording of three comments and one refusal message was corrected; no command changed). The same replacement in
# from_coder.md and p0mix-a4/HANDOVER-A4.md; every text must be found exactly once.
#   python -I a4_handover_fix11.py REPO
import io
import sys

repo = sys.argv[1]
FILES = [repo + "/from_coder.md", repo + "/build2/coder-grammar-20261127/p0mix-a4/HANDOVER-A4.md"]
PAIRS = [
    (
        u"конца — см. выше), `a4_checks.sh` (получен из `fu_checks.sh`).\n",
        u"конца — см. выше), `a4_checks.sh` (получен из `fu_checks.sh`; прочитан для A4 в 02:32 SP: команды не менялись,\n"
        u"  поправлены только слова трёх комментариев и одного сообщения об отказе, где ещё говорилось о дополнении).\n",
    ),
    (
        u"  наблюдением; корпус по источникам 1926 чтения). **Тот же черновик, никогда не запускался:** `a4_closure.py` (связка `graph-parts-p0a401`; числа описания читает из\n"
        u"  расписок среза).",
        u"  наблюдением; корпус по источникам 1926 чтения — сверено в 02:32 SP по правилу (`a3_counts.py`): ожидания до A4\n"
        u"  держат 697 записей и 642 источников корпуса, 642 × 3 = 1926; расписка `p0mix-a4/probe/counts/counts.out`).\n"
        u"  **Тот же черновик, никогда не запускался:** `a4_closure.py` (связка `graph-parts-p0a401`; числа описания читает из\n"
        u"  расписок среза).",
    ),
]
for path in FILES:
    text = io.open(path, encoding="utf-8", newline="").read()
    for old, new in PAIRS:
        if text.count(old) != 1:
            raise SystemExit("A4-HANDOVER-FIX11-REFUSED: %s: the text is found %d times: %r" % (path, text.count(old), old[:70]))
        text = text.replace(old, new)
    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("written %s" % path[-40:])
