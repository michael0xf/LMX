# The wide checks of the set coder-p0a402 (the slice P0/MIX A4): the closing check of the receipts and the section of
# the published witness, every number read from the receipts. Derived from coder's a3/a4_witness_wide.py (handover
# steps/handoff/coder-20261129/) for the rerun after the build2 cleanup (opus, LMX-A4-WIDE-RECOVERY-20261129-02): the
# receipts are in the fresh accept-r1/, the tools in dev/acceptance/a4-wide/. Any refusal of a step -- exit 126/127,
# a missing log, guard or verdict, a count other than the base's -- stops it, whatever seq05.sh answered.
#   python -I a4_witness_wide.py REPO --check     the closing check only (prints A4-WIDE-CHECK PASS)
#   python -I a4_witness_wide.py REPO             the check, then the section written into the witness
import importlib.util
import io
import os
import re
import subprocess
import sys
from collections import Counter

repo = sys.argv[1]
CHECK_ONLY = len(sys.argv) > 2 and sys.argv[2] == "--check"
T = repo + "/dev/acceptance/a4-wide/"
B = repo + "/build2/coder-grammar-20261127/"
A = B + "p0mix-a4/a4-02/"
ACC = A + "accept-r1/"
BASEDIR = T + "baseline-a2/"
W = repo + "/steps/witnesses/p0-graph-parts-20261129/notes.md"


def stop(message):
    raise SystemExit("A4-WIDE-REFUSED: " + message)


def text_of(path):
    try:
        return io.open(path, encoding="utf-8", errors="replace").read()
    except IOError:
        stop("missing " + path)


def run(*words):
    return subprocess.run(words, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, cwd=B).stdout.decode("utf-8", "replace")


# ---- the receipts -------------------------------------------------------------------------------------------------
log = text_of(ACC + "seq05.out")
if "SEQ05-EXIT 0" not in log:
    stop("the sequence did not end with 0")
starts = re.findall(r"SP (\d\d:\d\d:\d\d) full list start", log)
ends = re.findall(r"SP (\d\d:\d\d:\d\d) sequence end", log)
if len(starts) != 1 or len(ends) != 1:
    stop("the times of the sequence")
# Every step's own answer (Codex -DEV-REVIEW-20261129-07): the full list answers 1 as on the base (its 48 known
# failures), every other step 0; seq05.sh stops at the first other answer (SEQ05-STOPPED).
if "SEQ05-STOPPED" in log:
    stop("the sequence stopped: %r" % re.findall(r"^SEQ05-STOPPED.*$", log, re.M))
for label, want in (("FULL", "1"), ("SELFTESTS", "0"), ("GRAPH-SET", "0"), ("GENERATIONS", "0"), ("COMPARE", "0")):
    got = re.findall(r"^%s-RC (\d+)$" % label, log, re.M)
    if got != [want]:
        stop("%s-RC: %r, expected [%r]" % (label, got, want))
# The guards ended normally: the exit line with the expected code, no refusal to start, no stop by the watchdog.
for path, want in (("full.log.guard", "1"), ("selftests.log.guard", "0"), ("g12/bootstrap-quick.guard", "0")):
    guard = text_of(ACC + path)
    if "NOT-STARTED" in guard or "STOPPED-BY-WATCHDOG" in guard:
        stop("the guard %s: %r" % (path, guard[-300:]))
    if not re.search(r"^exit %s at \d\d:\d\d:\d\d; minutes " % want, guard.replace("\r", ""), re.M):
        stop("the guard %s does not end with exit %s: %r" % (path, want, guard[-300:]))
for path in ("full.log", "selftests.log", "graph-set.out", "g12/bootstrap-quick.log", "g12-compare.out"):
    text_of(ACC + path)
# The bases are in Git (Codex LMX-A4-WIDE-BASELINES-IN-GIT-20261129-06): dev/acceptance/a4-wide/baseline-a2/. The
# candidate's lines are normalized by the functions of full_cmp2.py itself, the base's are stored normalized.
spec = importlib.util.spec_from_file_location("full_cmp2", T + "full_cmp2.py")
full_cmp2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(full_cmp2)
base_verdicts = [line for line in text_of(BASEDIR + "full-verdicts.txt").split("\n") if line.strip()]
base_failures = [line for line in text_of(BASEDIR + "full-failures.tsv").split("\n") if line.strip()]
text_of(ACC + "full.log")
text_of(ACC + "full/failures.tsv")
new_verdicts = full_cmp2.verdicts(ACC + "full.log")
new_failures = full_cmp2.failures(ACC + "full/failures.tsv")
classes = dict(Counter(row.split("\t")[0] for row in new_failures))
# The comparison written for the receipt (full-compare.out): multisets and classes, independent of the order of output.
with io.open(ACC + "full-compare.out", "w", encoding="utf-8", newline="\n") as handle:
    handle.write("verdict lines: base %d | new %d | equal as multisets: %s\n" % (
        len(base_verdicts), len(new_verdicts), Counter(new_verdicts) == Counter(base_verdicts)))
    for line in sorted((Counter(base_verdicts) - Counter(new_verdicts)).elements())[:20]:
        handle.write("   - %s\n" % line[:200])
    for line in sorted((Counter(new_verdicts) - Counter(base_verdicts)).elements())[:20]:
        handle.write("   + %s\n" % line[:200])
    handle.write("failures: base %d | new %d | equal as multisets: %s\n" % (
        len(base_failures), len(new_failures), Counter(new_failures) == Counter(base_failures)))
    handle.write("by class (new): %s\n" % ", ".join("%s %d" % (k, classes[k]) for k in sorted(classes)))
if len(base_verdicts) != 1643 or len(base_failures) != 48:
    stop("the bases of the full list: %d verdict lines, %d failures" % (len(base_verdicts), len(base_failures)))
if Counter(new_verdicts) != Counter(base_verdicts) or Counter(new_failures) != Counter(base_failures) \
        or classes != {"EXIT": 30, "RUN": 2, "L2": 16}:
    gone = sorted((Counter(base_verdicts) - Counter(new_verdicts)).elements())[:10]
    came = sorted((Counter(new_verdicts) - Counter(base_verdicts)).elements())[:10]
    stop("the full list is not the base's: verdicts %d/%d, failures %d/%d, classes %r; - %r; + %r" % (
        len(new_verdicts), len(base_verdicts), len(new_failures), len(base_failures), classes, gone, came))
if not re.findall(r"SUITE 237 rows, 48 failures", text_of(ACC + "full.log")):
    stop("the line of the full list")
if not re.findall(r"SUITE 17 rows, 0 failures", text_of(ACC + "selftests.log")):
    stop("the kernel self-tests")
graph_set = text_of(ACC + "graph-set.out")
parts = re.findall(r"part \d: rows (\d+), failed \(tool exit not 0\) (\d+)", graph_set)
if len(parts) != 4:
    stop("the four parts of the graph set")
# The graph set: first the exact equality of the two sets of names, then every verdict line equal to the base's.
base_graph = {}
for line in text_of(BASEDIR + "graph-verdicts.tsv").split("\n")[1:]:
    if line.strip():
        name, verdict = line.split("\t", 1)
        base_graph[name] = verdict.strip()
rows_dir = ACC + "graph/graph-rows/"
new_names = set(name[:-8] for name in os.listdir(rows_dir) if name.endswith(".verdict")) if os.path.isdir(rows_dir) else set()
if len(base_graph) != 665 or new_names != set(base_graph):
    stop("the names of the graph set: base %d, candidate %d, only in the base %r, only in the candidate %r" % (
        len(base_graph), len(new_names), sorted(set(base_graph) - new_names)[:10], sorted(new_names - set(base_graph))[:10]))
rows = []
for name in sorted(base_graph):
    new = text_of(rows_dir + name + ".verdict").strip()
    rows.append((name, "equal" if new == base_graph[name] else "changed", base_graph[name], new))
with io.open(ACC + "graph-verdicts-vs-a2-baseline.tsv", "w", encoding="utf-8", newline="\n") as handle:
    for name, group, old, new in rows:
        handle.write("%s\t%s\t%s\t%s\n" % (name, group, old.split(" | ")[1], new.split(" | ")[1]))
equal = [row for row in rows if row[1] == "equal"]
changed = [row for row in rows if row[1] == "changed"]
green = [row for row in equal if "interp=PASS native=PASS forced=PASS" in row[3]]
if len(rows) != 665 or len(changed) or len(equal) != 665 or sum(int(p[0]) for p in parts) != 665 \
        or len(green) != 502 or len(equal) - len(green) != 163:
    stop("the graph set against the base: rows %d equal %d changed %d; first changed %r" % (
        len(rows), len(equal), len(changed), changed[:3]))
quick = text_of(ACC + "g12/bootstrap-quick.log")
if "BOOTSTRAP quick 0 failures" not in quick:
    stop("bootstrap quick")
smoke = re.findall(r"^SUITE (10) rows, 0 failures", quick, re.M)
if not smoke or "PASS generation: the smoke list with the new frontend and runtime" not in quick:
    stop("the 10 pinned smoke rows in bootstrap quick")
compare = text_of(ACC + "g12-compare.out")
need_compare = ["G12-COMPARE exit 0", "difference of the two manifests (empty = agree): 0 lines"]
if any(item not in compare for item in need_compare) or compare.count("PE-MASKED differing bytes: 0") != 3 \
        or len(re.findall(r"^SAME 1 ", compare, re.M)) != 5 or len(re.findall(r"^EXE-SAME 1 ", compare, re.M)) != 3:
    stop("the fixed point G1 = G2:\n" + compare[-500:])
inputs = re.findall(r"g[12]: (\d+) files", compare)
if len(inputs) != 2 or inputs[0] != inputs[1]:
    stop("the consumed inputs of the two generations: %r" % inputs)

print("A4-WIDE-CHECK PASS: full 237/48 equal to the base; selftests 17/0; graph rows %d equal %d changed %d; "
      "bootstrap quick 0 failures; G1 = G2 (SAME 5, EXE-SAME 3, PE-masked 0); inputs %s" % (len(rows), len(equal),
                                                                                          len(changed), inputs))
if CHECK_ONLY:
    sys.exit(0)
witness = text_of(W)
if "## Широкие проверки набора" in witness:
    stop("the witness holds the section already")
if witness.count("## Расписки") != 1:
    stop("the heading of the receipts")
smoke_text = ("; дым %s rows, 0 failures" % smoke[0]) if smoke else ""

SECTION = u"""## Широкие проверки набора

Последовательность `seq05` того же набора после публикации, по [политике компонентной сборки](../../../to_fable2_fast_build.md):
на копии стадии (`stage-p0a4-02-wide`) и на чистой стадии `stage-p0a4-02-pure`, сделанной из неё, %s–%s; стадия
зарегистрированной связки `graph-parts-p0a402` осталась нетронутой. Ожидание каждой строки: равно базе
`coder-p0a2f02` (расписки базы — `p0mix-a2/fu-02/accept/`). Все части равны базе.

Первая попытка в 12:28 не исполнила ни одной проверки: уборка `build2` 29 ноября безвозвратно удалила инфраструктуру
последовательности (memory guard `guarded_build.ps1`, `pe_mask_cmp.py`, `gen_accept.sh`, `graph_set.sh`, списки строк
набора графа `w21-7-g1g2-20261125/graph-full-*.tsv`, список дыма `stage-g12-1j`). Повтор — со сценариями из
`dev/acceptance/a4-wide/` (копии сценариев coder из передачи, изменены только пути) и восстановленными входами:
guard восстановлен Codex в точности по записи его создания и правки в журнале Fable, PE-компаратор реализован
заново и сверяет две области, как `exe-same` (оба в `dev/acceptance/`); 665 строк набора графа — Codex по
журналам базы A2 (`dev/acceptance/a4-wide/graph-full-1..4.tsv`, происхождение — `row-provenance.tsv`); четыре части
набора шли одна за другой, а не параллельно; список дыма — тот, что закрепляет конфигурация lmx-dev
(`codex-w3-generation-smoke10.tsv`, 10 строк, sha `ffcc9ba2`; в Git — `dev/acceptance/a4-wide/service-smoke.tsv`).
Базы сравнения — в Git: `dev/acceptance/a4-wide/baseline-a2/` (665 вердиктов набора графа, 1643 нормализованные
строки полного списка, 48 строк его отказов). Код ответа каждого этапа сверен отдельно (полный список 1 из-за 48
прежних отказов, остальные 0), как и штатное завершение каждого guard.

| Проверка | Результат | Расписка (`p0mix-a4/a4-02/accept-r1/`) |
| --- | --- | --- |
| Полный список (`tests/full-suite.tsv`) | SUITE 237 rows, 48 failures (EXIT 30, L2 16, RUN 2); 1643 строки вердиктов равны базе как мультимножество; 48 строк отказов равны как мультимножество после свёртки пути каталога приёмки | `full/failures.tsv`, `full-compare.out` |
| Самопроверки ядра | SUITE 17 rows, 0 failures | `selftests/` |
| Набор графа | 665 вердиктов; сравнение с вердиктами базы: equal %d, changed %d, missing 0 (зелёные с обеих сторон %d, красные %d) | `graph-verdicts-vs-a2-baseline.tsv`, `graph/graph-compare.tsv` |
| Самосборка: `bootstrap quick` на чистой стадии `stage-p0a4-02-pure` | BOOTSTRAP quick 0 failures%s; два поколения целиком | `g12/bootstrap-quick.log` |
| Фиксированная точка G1 = G2 | SAME ×5, EXE-SAME ×3 (PE без двух меток времени: 0 различающихся байт); потреблённые входы %s = %s, манифесты равны | `g12-compare.out` |

""" % (starts[0][:5], ends[0][:5], len(equal), len(changed), len(green), len(equal) - len(green), smoke_text, inputs[0], inputs[1])

witness = witness.replace(u"## Расписки", SECTION + u"## Расписки", 1)
io.open(W, "w", encoding="utf-8", newline="\n").write(witness)
print("written: the wide section %s-%s into %s" % (starts[0], ends[0], W))
print("  graph rows %d equal %d changed %d green both %d | inputs %s" % (len(rows), len(equal), len(changed), len(green), inputs))
