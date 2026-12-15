# Working tool of coder: the bullet about the MIX receipt script in the A4 section of the hand-over is replaced by what
# happened (the script ran to the end on the four smaller roots and the prepared fixtures; on docs not to the end).
# The same replacement in from_coder.md and p0mix-a4/HANDOVER-A4.md; every marker must be found exactly once.
#   python -I a4_handover_fix3.py REPO
import io
import sys

repo = sys.argv[1]
FILES = [repo + "/from_coder.md", repo + "/build2/coder-grammar-20261127/p0mix-a4/HANDOVER-A4.md"]
START = u"- **Репетиция `a4_mix.py` не окончена:**"
END = u"- **Что проверено, а что нет:**"
NEW_BULLET = (
    u"- **Сценарий расписки MIX (`a4_mix.py`) прогнан до конца не на всём корпусе:** 02:12–02:18 SP 29 Nov на четырёх\n"
    u"  меньших корнях (`selfbuild/tools`, `selfbuild/src`, `tests/parser`, `selfbuild/tests`) и на подготовленных фикстурах\n"
    u"  A4, инструментом набора `coder-p0a2f02`, без `docs`: 2074 файлов, 64 источника с метками, 123 метки; по строкам\n"
    u"  64 чтения из 64 равны, каждым разрезом классов обзора 465 из 465, различий 0 (расписки `p0mix-a4/mix-rehearsal-3/`).\n"
    u"  Абсолютные диапазоны и строки дерева меток на месте: у `mix_marks_chars.lmx` — `6,11,12`, `20,22,23`, `31,33,34`\n"
    u"  (открытие, закрытие, позиция продолжения в байтах корня) и `MIX at 2`, `MIX at 3`, `MIX at 3` (символ атома перед\n"
    u"  меткой — знак после многобайтового `é` и после экранированного `\\\"`); у `mix_mark_plain.lmx` — `3,14,15`. Первая\n"
    u"  репетиция со всеми пятью корнями (00:11–00:44) остановлена мной во второй фазе, на источниках с метками под `docs`:\n"
    u"  чтение `lines boundaries` на больших файлах с 2000 стартов строк не окончилось за 33 минуты. После этого пределы\n"
    u"  снижены (200 стартов строк и 300 секунд на запуск в режиме с наблюдением, где контроль повторного `continue`\n"
    u"  считает строки), первый этап печатается сразу, в расписку добавлены диапазоны меток и строки дерева меток. На\n"
    u"  корне `docs` сценарий до конца НЕ прогнан.\n"
)
OLD_TAIL = u"`a4_graph.py` (не запускался) и `a4_mix.py` (репетиция не окончена — см. выше)"
NEW_TAIL = u"`a4_graph.py` (не запускался: нужен режим `check … parts`) и `a4_mix.py` на корне `docs` (не прогнан до конца — см. выше)"
for path in FILES:
    text = io.open(path, encoding="utf-8", newline="").read()
    a = text.find(START)
    b = text.find(END)
    if a < 0 or b < 0 or a >= b or text.count(START) != 1 or text.count(END) != 1:
        raise SystemExit("A4-HANDOVER-FIX3-REFUSED: %s: the markers are not found once (%d, %d)" % (path, a, b))
    text = text[:a] + NEW_BULLET + text[b:]
    if text.count(OLD_TAIL) != 1:
        raise SystemExit("A4-HANDOVER-FIX3-REFUSED: %s: the tail is found %d times" % (path, text.count(OLD_TAIL)))
    text = text.replace(OLD_TAIL, NEW_TAIL)
    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("written %s" % path[-40:])
