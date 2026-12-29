# const-rows: notes (mac-haiku subagent)

Status: the 14 program files and ROWS.tsv are written. No window run has been made: mac-haiku paused the window for the 233J release. The rows whose expectation comes from the tool are `pending` in ROWS.tsv and have no answer here yet.

## Files

- `programs/<case>.lm2`: the method road (entry `Probe\run`, ends with `end: Probe`).
- `programs/<case>_letter.lm2`: the letter road. Its BookDriver tail is checked identical to the tail of `field_path_const_letter.lm2`.
- `ROWS.tsv`: 14 rows, 7 cases on both roads. Test file column is relative to sources/tests, so the programs go to `sources/programs/`.

## Rows

| case | row (method / letter) | expected | source of the expectation | status |
| --- | --- | --- | --- | --- |
| 1. a constant of a constant | field_path_const_of_const / _letter | 5 | the value given in the task | not run |
| 2. two `const` blocks | field_path_const_two_blocks / _letter | 5 | the value given in the task | not run |
| 3. a nearer VARIABLE of the same name | field_path_const_near_variable / _letter | pending | the tool | not run |
| 4. `const: B :double 2.5`, `a :int B` | field_path_const_double / _letter | pending | the tool: same words and exit as the control row | not run |
| 4 control: the number written in its place | field_path_const_double_written / _letter | pending | the tool | not run |
| 5. a circle of constants | field_path_const_circle / _letter | pending | the tool | not run |
| 6. `[B]int` with B a constant | field_path_const_array_extent / _letter | pending | the tool | not run |

Notes column of ROWS.tsv names the proved sentence: CONST-FORM.md «What is made» items 2, 4, 5, 6 and «What is NOT made» for case 6; LMX_semantics #primitive-graph-values for cases 1 and 2.

## What each program does

- of_const: `const:` holds `B :int 5` and `C :int B`; `Inner` has `a :int C`; the path `Probe\Inner\a` is read.
- two_blocks: one `const:` block above `Inner` holds `B :int 2`, a second one below `Inner` holds `C :int 3`; `a :int B + C`. The second block also covers the constant below (item 6).
- near_variable: `const:` at Probe holds `B :int 5`; `Inner` has its own variable `B :int 7` at the same level as `a :int B`; the method `get()` returns `a`. The nearest declaration of B is the variable, so the expression stays.
- double: `const:` holds `B :double 2.5`; `Inner` has `a :int B`; the path is read.
- double_written (control): no `const:`; `Inner` has `a :int 2.5`; the path is read. The row `field_path_const_double` must give the same refusal words and exit as this row.
- circle: `const:` holds `B :int C` and `C :int B`; `Inner` has `a :int B`; the path is read.
- array_extent: `const:` holds `B :int 3`; `Inner` has `a :[B]int [1 2 3]` and the method `get()` returns `a[2]`. The expectation is what the tool does today, whether it refuses or runs.

## Tool and sources (checked, not run)

- Tool: `build/texts/mc/v3/lmx` (2723328 bytes, built 29 Dec 12:26), with `build/texts/mc/v3/lmx.build` beside it. `target_row.sh` reads that file, so it is copied too.
- Sources: `build/texts/mc/v3.src/kernel` is identical to `build/texts/mc/f41/kernel` (`diff -rq` empty), and `recipe.lm2`, `tool-program.lm2` are identical too. `build/texts/mc/f42/kernel` differs in `interpreter.lm2` and `walk.lm2`, so f42 is not used. The GEN sources are therefore a copy of f41 (kernel, tests, programs, recipe.lm2, tool-program.lm2).

## Steps when the window is free (not done)

1. `build/mac-haiku/const-rows/gen-v3/3/`: copy `lmx` and `lmx.build` from `build/texts/mc/v3/` (cp -c).
2. `build/mac-haiku/const-rows/gen-v3/sources/`: copy `kernel`, `tests`, `programs`, `recipe.lm2`, `tool-program.lm2` from `build/texts/mc/f41/` (cp -c -R), then copy the 14 files of `dev/k3-work/mac-haiku/const-rows/programs/` into `sources/programs/`.
3. Discovery run through the window, with ROWS.tsv as it is (pending rows report `FAIL exit N, expected pending` or `REFUSED ...`):
   `python3 -B dev/k3-work/texts/window/window.py run --jobs 2 --minutes 40 --mib 600 "mac-haiku: const-rows discovery" -- sh dev/k3-work/mac/mac_acceptance.sh build/mac-haiku/const-rows/gen-v3 build/mac-haiku/const-rows/run1 --jobs 2 --table dev/k3-work/mac-haiku/const-rows/ROWS.tsv`
4. From `run1/results.tsv` and `run1/<row>/tool.out` and `tool.err`, record the exit and words for each pending row below and in ROWS.tsv. Then compare the values of rows 1 and 2 and the refusal of the control with the constant form.
5. Final run into `build/mac-haiku/const-rows/run2` with the filled table; all rows must PASS. A row that does not match is reported here, not fitted.

## Tool answers (to fill after step 4)

Pending. Each row will get: exit, the first words the tool said, and the folder `run1/<row>` that gave it.
