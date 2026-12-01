# Working tool of coder: the section of the wide checks of the set coder-p0a205 inserted into the published witness of the
# slice P0/MIX A2, every number read from the receipts; and the paragraph that names the observations apart (Sol,
# SOL-CODER-P0MIX-A2-LIMITS-20261128). The generator refuses to write when a receipt is not the one expected before
# the run.   python -I a2_witness_wide.py REPO
import io
import re
import subprocess
import sys

repo = sys.argv[1]
T = "C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble/"
B = repo + "/build2/coder-grammar-20261127/"
A = B + "p0mix-a2/a2-05/"
ACC = A + "accept/"
BASE_ACC = B + "p0mix-a1/a1-02/accept/"
W = repo + "/steps/witnesses/p0-sequential-input-20261128/notes.md"


def stop(message):
    raise SystemExit("A2-WIDE-REFUSED: " + message)


def text_of(path):
    try:
        return io.open(path, encoding="utf-8", errors="replace").read()
    except IOError:
        stop("missing " + path)


def run(*words):
    return subprocess.run(words, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, cwd=B).stdout.decode("utf-8", "replace")


# ---- the receipts -------------------------------------------------------------------------------------------------
log = text_of(A + "seq05.out")
if "SEQ05-EXIT 0" not in log:
    stop("the sequence did not end with 0")
starts = re.findall(r"SP (\d\d:\d\d:\d\d) full list start", log)
ends = re.findall(r"SP (\d\d:\d\d:\d\d) sequence end", log)
if len(starts) != 1 or len(ends) != 1:
    stop("the times of the sequence")
full = run("python", "-I", T + "full_cmp2.py", BASE_ACC, ACC)
need_full = ["verdict lines: old 1643 | new 1643 | equal as multisets: True",
             "failures: old 48 | new 48 | equal as multisets: True",
             "by class (new): {'EXIT': 30, 'RUN': 2, 'L2': 16}"]
if any(item not in full for item in need_full):
    stop("the full list is not the base's:\n" + full[-600:])
suites = re.findall(r"SUITE 237 rows, 48 failures", text_of(ACC + "full.log"))
if not suites:
    stop("the line of the full list")
selftests = re.findall(r"SUITE 17 rows, 0 failures", text_of(ACC + "selftests.log"))
if not selftests:
    stop("the kernel self-tests")
graph_set = text_of(A + "accept/graph-set.out")
parts = re.findall(r"part \d: rows (\d+), failed \(tool exit not 0\) (\d+)", graph_set)
if len(parts) != 4:
    stop("the four parts of the graph set")
verdicts = run("python", "-I", T + "verdict_cmp.py", BASE_ACC + "graph/graph-rows", ACC + "graph/graph-rows",
               ACC + "graph-verdicts-vs-p0a102.tsv")
rows = [line.split("\t") for line in text_of(ACC + "graph-verdicts-vs-p0a102.tsv").split("\n") if line.strip()]
equal = [row for row in rows if row[1] == "equal"]
changed = [row for row in rows if row[1] == "changed"]
green = [row for row in equal if "interp=PASS native=PASS forced=PASS" in row[2]]
if len(rows) != 665 or len(changed) or len(equal) != 665 or len(parts) and sum(int(p[0]) for p in parts) != 665:
    stop("the graph set against the base: rows %d equal %d changed %d; %r" % (len(rows), len(equal), len(changed), verdicts[-300:]))
quick = text_of(ACC + "g12/bootstrap-quick.log")
if "BOOTSTRAP quick 0 failures" not in quick:
    stop("bootstrap quick")
smoke = re.findall(r"smoke (\d+) rows, 0 failures", quick)
compare = text_of(A + "accept/g12-compare.out")
need_compare = ["G12-COMPARE exit 0", "difference of the two manifests (empty = agree): 0 lines"]
if any(item not in compare for item in need_compare) or compare.count("PE-MASKED differing bytes: 0") != 3 \
        or len(re.findall(r"^SAME 1 ", compare, re.M)) != 5 or len(re.findall(r"^EXE-SAME 1 ", compare, re.M)) != 3:
    stop("the fixed point G1 = G2:\n" + compare[-500:])
inputs = re.findall(r"g[12]: (\d+) files", compare)
if len(inputs) != 2 or inputs[0] != inputs[1]:
    stop("the consumed inputs of the two generations: %r" % inputs)

witness = text_of(W)
if "## Широкие проверки набора" in witness:
    stop("the witness holds the section already")
if witness.count("## Расписки") != 1:
    stop("the heading of the receipts")
smoke_text = ("; дым %s rows, 0 failures" % smoke[0]) if smoke else ""

SECTION = u"""## Широкие проверки набора

Последовательность `seq05` того же набора после публикации, по [политике компонентной сборки](../../../to_fable2_fast_build.md):
на копии стадии (`stage-p0a2-05-wide`) и на чистой стадии `stage-p0a2-05-pure`, сделанной из неё, %s–%s; стадия
зарегистрированной связки `sequential-input-p0a205` осталась нетронутой. Ожидание каждой строки: равно базе
`coder-p0a102` (расписки базы — `p0mix-a1/a1-02/accept/`). Все части равны базе.

| Проверка | Результат | Расписка (`p0mix-a2/a2-05/accept/`) |
| --- | --- | --- |
| Полный список (`tests/full-suite.tsv`) | SUITE 237 rows, 48 failures (EXIT 30, L2 16, RUN 2); 1643 строки вердиктов равны базе как мультимножество; 48 строк отказов равны как мультимножество после свёртки пути каталога приёмки | `full/failures.tsv`, `full-compare.out` |
| Самопроверки ядра | SUITE 17 rows, 0 failures | `selftests/` |
| Набор графа | 665 вердиктов; сравнение с вердиктами базы: equal %d, changed %d, missing 0 (зелёные с обеих сторон %d, красные %d) | `graph-verdicts-vs-p0a102.tsv`, `graph/graph-compare.tsv` |
| Самосборка: `bootstrap quick` на чистой стадии `stage-p0a2-05-pure` | BOOTSTRAP quick 0 failures%s; два поколения целиком | `g12/bootstrap-quick.log` |
| Фиксированная точка G1 = G2 | SAME ×5, EXE-SAME ×3 (PE без двух меток времени: 0 различающихся байт); потреблённые входы %s = %s, манифесты равны | `g12-compare.out` |

""" % (starts[0][:5], ends[0][:5], len(equal), len(changed), len(green), len(equal) - len(green), smoke_text, inputs[0], inputs[1])

NAMED = u"""Три наблюдения названы раздельно (Sol, `SOL-CODER-P0MIX-A2-LIMITS-20261128`).

- «Нет роста»: контроль повторного `continue` в режиме `parts` пересчитывает узлы дерева, строки наблюдения и код
  диагностики до и после вызова без дополнения. Он показывает, что ничего не прибавилось, а не равенство структуры на
  каждом разрезе: запись в существующий узел или строку он не видит. Это наблюдение инструмента на малых фиксурах.
- «Структура на разрезе»: сравнение формы и диапазонов узлов, содержимого наблюдения и диагностики до и после
  повторного `continue` на нескольких малых фиксурах. Этой проверки в срезе нет; она входит в дополнение к A2.
- «Структурное равенство»: итоговое сравнение каждого чтения частями с чтением целиком — дерево, диагностика и строки
  наблюдения. Им проверен весь корпус выше; большая выжимка по строкам ограничена 2000 стартов строк, итоговое
  сравнение не ограничено.

Повторное измерение отступа незавершённой строки с каждым пришедшим байтом — не окончательный договор читателя: длина
префикса задаётся источником и может включать произвольный горизонтальный пробел после точек уровня. До закрытия A4
скан префикса становится возобновляемым: линейные посещения байта на двух местах — начальный префикс и просмотр
следующей строки.

"""
anchor = u"### Счётчики под gdb"
if witness.count(anchor) != 1:
    stop("the anchor of the named observations")
witness = witness.replace(anchor, NAMED + anchor, 1)
witness = witness.replace(u"## Расписки", SECTION + u"## Расписки", 1)
io.open(W, "w", encoding="utf-8", newline="\n").write(witness)
print("written: the wide section %s-%s and the named observations into %s" % (starts[0], ends[0], W))
print("  graph rows %d equal %d changed %d green both %d | inputs %s" % (len(rows), len(equal), len(changed), len(green), inputs))
