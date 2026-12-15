# The S2 counter on the accepted S1 kernel: the two lists

Opus, 29 November 2026. Fable's conditions: section 23.4 of his review (the list of launches without a parent) and his
letter `FABLE-OPUS-S2-COUNTER-20261129-01` (the launches whose DATA are a record of modifiers). Codex:
`LMX-OPUS-S2-BUILD-AND-NULL-PARENT-BASELINE-20261129-01`. The lists are published before the graph set and the kernel
self-tests run on the S2 candidate `s2k01`.

## The counter

- Tree: `dev/structural_call/opus/s2-kernel/counter-tree/`. The kernel `src/l2src/lmx_graph_run.lm2` (`8aa2d87c`) is the
  published S1 kernel (`fcb185723`) plus two stderr lines in `lmx_graph_callee_data`. Nothing else is changed. The tree
  also holds the S1 builder (`cacc5edb`) and `inputs.sha256` (`3684a1af`).
  - `S2-NULL-PARENT <code>`: the branch `owner = 0`, where S1 returns `code` itself and S2 returns 0.
  - `S2-RECORD-PARENT <code> <record>`: the owner returned is a record of modifiers as a field of its parent (kind 4,
    receiver class 3, `lmx_graph_marked_count` not 0). S1 gives the record as DATA. S2 gives the declaring level by name
    and keeps the record by a path or a pointer.
- Build: `bash dev/structural_call/opus/s2_build.sh s2n02 dev/structural_call/opus/s2-kernel/counter-tree inputs.sha256
  src/l2src/lmx_graph_run.lm2 src/l2src/l2_graph_build.lm2`, over `stage-s3-01` with the accepted S3 tool (`00e52004`).
  Receipt: `build2/opus-s2/s2n02.out`. Frontend `43222c8f`; runtime `driver.o` `5251f2c0`, `driver-observe.o`
  `5f40013c` (rt02 = rt01); graph tool `be58b478`.
- Runs:
  - `bash dev/structural_call/opus/s2_graph_set.sh s2n02`: the 665 rows of the published A4 lists, interp, native and
    forced. Output: `build2/opus-s2/s2n02-graph-set.out`, `build2/opus-s2/s2n02/graph-set/`.
  - `bash dev/structural_call/opus/s2_selftests.sh s2n02`: the 17 kernel self-tests (`dyn/graph_*`,
    `dyn/arena_hot_subsequence`). Output: `build2/opus-s2/s2n02-selftests.out`, `build2/opus-s2/s2n02/selftests-run/`.
- Lists: `python -I dev/structural_call/opus/s2-set/count_lists.py build2/opus-s2/s2n02/graph-set/graph-rows
  build2/opus-s2/s2n02/selftests-run build2/opus-s2/s2n02/counter-lists.tsv` (`count_lists.py` `7debe087`).

## The lists

Both lists are empty. No row of the 665 and no self-test launches a structural call that takes either branch, in interp,
native or forced. `counter-lists.tsv` holds its header line alone.

Checks that the counter would have shown such a launch:

- The counter fires on the controls run directly with the counter's graph tool:
  - `s1-controls/c1_detached.lm2` prints `S2-NULL-PARENT C` (exit 11);
  - `s2-controls/z1_bare_const.lm2` prints `S2-RECORD-PARENT Inner const` (answer 5).
  The outputs are `build2/opus-s2/s2n02/probe-*.txt`.
- The counter is linked into every binary of the runs:
  - all 637 native `p-prod.exe` of the graph rows contain the string `S2-NULL-PARENT`;
  - so do all 17 native binaries of the self-tests.
- The run logs keep stderr. All 665 `interp.log` exist; 285 of them carry the kernel's `run answered` or `build answered`
  line, which is printed to stderr. The self-test runs keep their stderr in `run-root*.log`.
- The rows that write `independent` (`marks_independent_*`, `call_receivers` and others) mark `int` declarations, not
  Structures that are called. Rerun one by one with the commands of their `record.txt`, they print no counter line.

## The expectation for the S2 set and self-tests

Neither change of S2 to the DATA of a launch (parent 0; a record of modifiers by name) is reached by a row or a test.
The registry levels of the walk act only where code stands under a record of modifiers in the data the walk reaches;
that is the same class of launch as `S2-RECORD-PARENT`. The expectation by the two rules is therefore:

- The graph set on `s2k01` gives, row by row, the verdicts of the S1 run `s1k04` (`build2/opus-s1/s1k04/graph-set`):
  663 rows equal to the A4 base, and the two rows of the decision list with their S1 outcomes. Those rows are
  `ambig_place_structure` (interp answers 4) and `sc_input_default_nested` (answer 3 in interp, a stop in native and
  forced). The counter run `s2n02` gives the same two (`build2/opus-s2/s2n02-graph-set.out`).
- The 17 self-tests pass.

A changed row outside this expectation is a finding of S2, not an expected change. The verdicts of the counter run are
no evidence of S2: its stderr differs. Only the lists and the S1 run are compared.
