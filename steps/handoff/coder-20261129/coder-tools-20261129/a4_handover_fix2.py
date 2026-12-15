# Working tool of coder: the object-level check of the dry suite module is written into the A4 section of the hand-over
# (from_coder.md and p0mix-a4/HANDOVER-A4.md). The replaced text must be found exactly once in each.
#   python -I a4_handover_fix2.py REPO
import io
import sys

repo = sys.argv[1]
FILES = [repo + "/from_coder.md", repo + "/build2/coder-grammar-20261127/p0mix-a4/HANDOVER-A4.md"]
OLD = (
    u"  цепочкой. В порождённом C прочитаны управление конца функции, цикл чтений и вызов `tmpfile()`. НЕ проверены:\n"
    u"  компоновка и выполнение — первый запуск `check FILE parts HOW` на фикстурах — цепочка A4.\n"
)
NEW = (
    u"  цепочкой. В порождённом C прочитаны управление конца функции, цикл чтений и вызов `tmpfile()`. То же для модуля\n"
    u"  набора с сухим `suite.lm2` (программный L1 `lmxtool.lm1` настоящего набора; 02:09–02:10 SP; расписки\n"
    u"  `p0mix-a4/probe/dry-compile/tool/`): L1 → C — exit 0; `gcc -c` — exit 0, 0 ошибок, 333 предупреждения — столько\n"
    u"  же, сколько у `lmxtool.c` настоящего набора (одно подставное определение `-DL2SB6164E8F68FCD9E3_char=char`).\n"
    u"  НЕ проверены: компоновка и выполнение — первый запуск `check FILE parts HOW` на фикстурах и первый прогон набора\n"
    u"  со свойством `graph` — цепочка A4.\n"
)
for path in FILES:
    text = io.open(path, encoding="utf-8", newline="").read()
    if text.count(OLD) != 1:
        raise SystemExit("A4-HANDOVER-FIX2-REFUSED: %s: the text is found %d times" % (path, text.count(OLD)))
    io.open(path, "w", encoding="utf-8", newline="").write(text.replace(OLD, NEW))
    print("written %s" % path[-40:])
