# Working tool of coder: the ten commands of the A4 section of the hand-over are made exact (where the sweeps write their
# summaries that the draft generator reads; the gdb counters for the four accepted fixtures; the witness). The same
# replacement in from_coder.md and p0mix-a4/HANDOVER-A4.md; every text must be found exactly once.
#   python -I a4_handover_fix7.py REPO
import io
import sys

repo = sys.argv[1]
FILES = [repo + "/from_coder.md", repo + "/build2/coder-grammar-20261127/p0mix-a4/HANDOVER-A4.md"]
PAIRS = [
    (
        u"  7. `python -I a4_graph.py GRAPH $B/p0mix-a4/a4-01/graph.tsv REPO/selfbuild/tools REPO/selfbuild/src REPO/tests/parser REPO/selfbuild/tests REPO/docs` (2.3)\n"
        u"  8. `python -I a4_mix.py GRAPH $B/p0mix-a4/a4-01/mix.tsv <те же пять корней>` (2.2)\n",
        u"  7. `python -I a4_graph.py GRAPH $B/p0mix-a4/a4-01/graph.tsv REPO/selfbuild/tools REPO/selfbuild/src REPO/tests/parser REPO/selfbuild/tests REPO/docs > $B/p0mix-a4/a4-01/graph.out 2>&1` (2.3)\n"
        u"  8. `python -I a4_mix.py GRAPH $B/p0mix-a4/a4-01/mix.tsv REPO/selfbuild/tools REPO/selfbuild/src REPO/tests/parser REPO/selfbuild/tests REPO/docs > $B/p0mix-a4/a4-01/mix.out 2>&1` (2.2; на `docs` сценарий до конца не прогнан — следить за временем)\n",
    ),
    (
        u"  10. `bash a4_exec.sh GRAPH FIXTURE $B/p0mix-a4/a4-01/exec/FIXTURE` — `check` (счётчики исполнителя 0) и `run` (положительный\n"
        u"      контроль) на принятых фикстурах графа (2.4); для чтения частями — та же схема под gdb с `check FILE parts lines`.\n",
        u"  10. `bash a4_exec.sh GRAPH FIXTURE $B/p0mix-a4/a4-01/exec/NAME` — для четырёх принятых фикстур графа (имя каталога —\n"
        u"      имя фикстуры без расширения: `graph_nested_square_call`, `graph_square_lines`, `graph_mix_nested`, `graph_nested_l2`):\n"
        u"      `check` (все девять входов исполнителя 0, построитель больше нуля) и `run` (положительный контроль: исполнитель\n"
        u"      входит) — (2.4). Вариант для чтения частями (`check FILE parts lines` под gdb) в `a4_exec.sh` не написан: заменить\n"
        u"      в нём слово `run` этим режимом. Затем свидетельство: `python -I a4_witness.py REPO a4_witness_text.md\n"
        u"      steps/witnesses/p0-graph-parts-20261129/notes.md`, сверка хешей (`witness_hashes.py`), `typo_scan.py`.\n",
    ),
    (
        u"`build2/coder-grammar-20261127/coder-tools-20261129/`, переписать копию после последней правки): `a4_controls.py`,\n",
        u"`build2/coder-grammar-20261127/coder-tools-20261129/`, переписана в конце смены): `a4_controls.py`,\n",
    ),
]
for path in FILES:
    text = io.open(path, encoding="utf-8", newline="").read()
    for old, new in PAIRS:
        if text.count(old) != 1:
            raise SystemExit("A4-HANDOVER-FIX7-REFUSED: %s: the text is found %d times: %r" % (path, text.count(old), old[:70]))
        text = text.replace(old, new)
    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("written %s" % path[-40:])
