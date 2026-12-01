# Working tool of coder: the hand-over names the mechanical rehearsal of a4_graph.py (three small sources, the tool of the
# base set that has no `check FILE parts` mode) and the directory of the third gdb run. The same replacement in
# from_coder.md and p0mix-a4/HANDOVER-A4.md; every text must be found exactly once.
#   python -I a4_handover_fix10.py REPO
import io
import sys

repo = sys.argv[1]
FILES = [repo + "/from_coder.md", repo + "/build2/coder-grammar-20261127/p0mix-a4/HANDOVER-A4.md"]
PAIRS = [
    (
        u"на опубликованном наборе (`p0mix-a4/probe/exec-local/`: на `check`",
        u"на опубликованном наборе (`p0mix-a4/probe/exec-local/`; третий прогон — `exec-local-2/`, пункт 10: на `check`",
    ),
    (
        u"  19 из 19, граф 26 из 26; размещённый frontend — пять исходов как в свидетельстве A3). НЕ проверено: выполнение самого режима\n"
        u"  `check … parts` (нужна сборка), `a4_graph.py` (не запускался: нужен режим `check … parts`) и `a4_mix.py` на корне `docs` (не прогнан до конца — см. выше), `a4_checks.sh` (получен из `fu_checks.sh`).\n",
        u"  19 из 19, граф 26 из 26; размещённый frontend — пять исходов как в свидетельстве A3); `a4_graph.py` — механически\n"
        u"  (02:30 SP, три источника `selfbuild/tests/dyn`, инструмент базового набора; расписка `p0mix-a4/probe/graph-rehearsal/`:\n"
        u"  сценарий дошёл до конца без ошибок, все 3 строки различающиеся — у базового инструмента нет этого режима: выход 1,\n"
        u"  строки `GRAPH-PARTS` нет, чтения −1, равенства −2). НЕ проверено: выполнение самого режима `check … parts` (нужна\n"
        u"  сборка), `a4_graph.py` как контроль среза (нужен режим `check … parts`) и `a4_mix.py` на корне `docs` (не прогнан до\n"
        u"  конца — см. выше), `a4_checks.sh` (получен из `fu_checks.sh`).\n",
    ),
]
for path in FILES:
    text = io.open(path, encoding="utf-8", newline="").read()
    for old, new in PAIRS:
        if text.count(old) != 1:
            raise SystemExit("A4-HANDOVER-FIX10-REFUSED: %s: the text is found %d times: %r" % (path, text.count(old), old[:70]))
        text = text.replace(old, new)
    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("written %s" % path[-40:])
