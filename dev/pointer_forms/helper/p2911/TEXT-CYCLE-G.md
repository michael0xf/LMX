# TEXT-CYCLE G — the size of the «актуальный синтаксический корпус»

Helper (C/G/H worker), 4 December 2026. Request ID: **CODER-HELPER-S5-TEXTCYCLE-20261204-S5**.
Norm: plan `next_core_tasks_v3.md` #source-roundtrip-after-parser-20261129 (:483–501) — «для всего актуального
синтаксического корпуса» (:481). All counts taken on the working tree at HEAD 6b13169a2+ (4 Dec 2026), `bash` `find`/`ls`
+ `python -I`; every command is reproducible as written. All paths absolute-rooted at `C:\Nyasha_Planet\LMX\`.

## 1. The table of counts

| # | set | count | counting command |
|---|---|---|---|
| 1 | parser-suite sources: `tests/parser/current/**.lmx` (incl. 5 subdirs: `call_data_revision`, `data_frames`, `dynamic_binding`, `imported_revision_2026-12-01`, `prefix_revision_2026-12-01`) | **723** | `find tests/parser/current -name '*.lmx' \| wc -l` |
| 2 | parser-suite expectations: rows in `tests/parser/current/expectations.json` | **556 rows / 499 distinct input paths** | `python -I -c "import json;d=json.load(open('tests/parser/current/expectations.json',encoding='utf-8'));print(len(d),len(set(r['path'] for r in d)))"` |
| 3 | — of which exit 0 (accepted) / exit 1 (refusal) | **447 / 109** | same, `Counter(r['exit'])` |
| 4 | — coverage: `.lmx` covered by ≥1 expectation path / not covered / expectation paths with no file under `current` | **493 / 230 / 6** (the 6 = the 5 explicitly chosen `imported` inputs of the README + 1 stale path) | walk `current` for `.lmx`, set-intersect with the expectation paths |
| 5 | graph fixture set (the checkout's only graph dir): `selfbuild/tests/graph` | **806 `.lm3` + 737 `.expected` + 14 `.lm2`** (1557 files) | `ls selfbuild/tests/graph/*.lm3 \| wc -l` (и `.expected`, `.lm2`) |
| 6 | dynamic set: `selfbuild/tests/dyn` | **205 `.lm2`** (all files) | `ls selfbuild/tests/dyn/*.lm2 \| wc -l` |
| 7 | leaf-writer test dirs: `dev/leaf_writer/haiku/l1_3/tests` / `dev/leaf_writer/sonnet/l1_3/tests` / `dev/leaf_writer/opus/l1/tree1c/tests` / `dev/leaf_writer/helper/l1_3` | **13 `.lm2` / 2 `.lm2` / 6 `.lm2` + 1 `.tsv` / no `tests` dir** | `find <dir> -type f \| wc -l` per dir |
| 8 | s5 stages' own tests (`<stage>/tests/graph`, the default fixtures of `lw_graph_part.sh`): stage-`a4e`, stage-`coder-ptrfix01` (newest) and stage-`seed-e1-20261204` | **806 `.lm3` + 737 `.expected` + 14 `.lm2`** in each — counts equal to row 5 (bytes NOT compared here; the recorded byte-level case: linux-s5-07 read the checkout's set — 96 programs and 2 expectations were other texts, the 101 verdict differences against `seed-e1-20261204` were all theirs) | `ls build2/opus-lw/stage-a4e/tests/graph/*.lm3 \| wc -l` (и `coder-ptrfix01`, `seed-e1-20261204`); `dev/leaf_writer/opus/l1/run_lw_parts.sh:29–34` — Read |
| 9 | s5 stage `tests/dyn` (stage-`coder-ptrfix01`) vs checkout | **206** vs **205** files — one file more in the stage; which one not inspected | `find build2/opus-lw/stage-coder-ptrfix01/tests/dyn -type f \| wc -l` |
| 10 | stage dirs holding `tests/graph` under `build2/opus-lw` | **219** | `ls -d build2/opus-lw/stage-*/tests/graph \| wc -l` |
| 11 | the wide set (the «665 programs» of the wide checks): `dev/acceptance/a4-wide/graph-full-{1..4}.tsv` | **167+166+166+166 = 665 rows** (+1 header each) | `for p in 1 2 3 4; do echo $(( $(wc -l < dev/acceptance/a4-wide/graph-full-$p.tsv) - 1 )); done` |
| 12 | — the wide-set runner reads `$S/tests/graph/NAME.lm3` (fallback `.lm2`) + `.expected` per row | runner selection | `dev/acceptance/a4-wide/rows_set.py:143–147` |
| 13 | `tests/doc_examples` | **1160 files = 18 `.lmx` + 1113 `.lm3`** + 20 json + 5 tsv + 2 py + 1 pyc + 1 md | `find tests/doc_examples -type f \| wc -l`; ext split by `sed 's/.*\.//' \| sort \| uniq -c` |
| 14 | `docs/spec/examples` | **226 files = 1 `.lmx` + 183 `.lm3`** + 18 md + 14 tsv + 7 json + 3 py | as row 13 |
| 15 | `docs/spec/patterns` | **1943 files = 134 `.lmx` + 337 `.lm3`** + 570 md + 277 json + 119 py + 82 png + 56 go + 49 cs + 44 hs + 41 java + 35 lisp + 33 jl + … (many-language pattern corpus) | as row 13 |
| 16 | adjacent parser dirs outside `current` (for completeness, not the `current` criterion): `tests/parser/imported` / `tests/parser/history` / `tests/parser/previous-l1` / `tests/catch_groups` / `tests/spec_revision_examples` / `tests/draft_examples` | **470 files (148 `.lmx`)** / **2** / **13** / **11 files (2 `.lmx`)** / **63 files (49 `.lm3`)** / **12 files (7 `.lmx` + 1 `.lm3`)** | `find <dir> -type f \| wc -l` per dir |
| 17 | the suite's own declared size (as of 2 Dec): «`current/expectations.json` содержит 531 прежних точных ожиданий» (`:4`); «531 запись относится к 474 различным входным файлам (469 current и пять явно выбранных imported-входов)» (`:18`) | stale vs rows 2–4 (556/499 today; `expectations.json` is modified in the working tree per `git status`) | `tests/parser/README.ru.md:4`, `:18` — Read |

## 2. Notes

| факт | файл:строка/путь | чем проверено |
|---|---|---|
| A top-level `tests/graph` does NOT exist; the graph fixture set of the checkout is `selfbuild/tests/graph`, and of a build stage `<stage>/tests/graph` (the default `FIXTURES`), the checkout's set being the exported fallback | `dev/leaf_writer/opus/l1/lw_graph_part.sh:29–32` | Read |
| The stage fixture rule: «the texts the stage was built with. A stage built from the seed holds only the old tests» | `dev/leaf_writer/opus/l1/run_lw_parts.sh:29–33` (head comment), `lw_graph_part.sh:29–32` | Read |
| The wide set is the graph SET of verdicts (run of `$S/tests/graph` in four parts), not the parser-suite and not a roundtrip receipt | `dev/acceptance/a4-wide/graph_set.sh:1–4` (head comment), `:27–29` | Read |
| Computed total of LMX-parseable candidate sources across rows 1, 5, 6, 7, 13, 14, 15, 16 (`.lmx`+`.lm3`+`.lm2`): 723 + 820 + 205 + 21 + 1131 + 184 + 471 + 207 ≈ **3 762** files (the 207 = imported 148 `.lmx` + catch_groups 2 `.lmx` + spec_revision 49 `.lm3` + draft 7 `.lmx` + 1 `.lm3`; `history`/`previous-l1` hold no parseable sources) — MY arithmetic over the rows above, NOT a recorded registry; the norm's «актуальный синтаксический корпус» has no canonical list file in the checkout («норма молчит» about its enumeration; the closest things are the expectations.json paths and the stage's `tests/graph` set) | — | computed from rows 1–16 |

## 3. Reading for the criterion

- The parser-suite (723 sources / 556 expectations) and the graph fixture set (806 `.lm3`) are the two largest fixed
  sets; the doc corpora (`doc_examples`, `spec/examples`, `spec/patterns`) add ~1.8 thousand `.lm3`/`.lmx` files with
  no expectation files.
- The stage's own `tests/graph` (row 8) is what an s5 acceptance actually reads; the checkout's copy can lag it in
  bytes while matching in count (`run_lw_parts.sh` head comment; linux-s5-07 case).
- Row 4 says 230 of the 723 parser sources carry no expectation row — a roundtrip receipt over «весь корпус» would
  cover them for the first time.
