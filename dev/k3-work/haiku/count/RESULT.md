# The interpreted acceptance programs: how many give their value (haiku, 24 December 2026)

Requested by fifth (and Opus): count again the programs of the acceptance that the interpreter runs, and say how many give their value
now, with the refusals by their exact words, most frequent first, each with two example programs.

## Caveat (added 24 December, later the same day): the numbers above are not final

- The run did not set the driver's environment (LMX_KERNEL_TEST_ROOT, LMX_KERNEL_TEST_MODULES, LMX_KERNEL_TEST_CASE, LMX_KERNEL_TEST_OUT).
  Measured later: with the environment the translated products of the 18 cases that were 'different' or 'crash' give 0 (18 of 18); without it
  they give 1, 2, 20 or 139. The same environment is needed by the interpreter wrapper (mac-opus).
- The wrapper was also missing the line `NativeRows\arena_root_from_to_to_int\bound(...)` after its root read; without it the kernel's
  methods have no ready C and the interpreter stops at c.getenv, c.puts, c.strlen, c.calloc (about 38 of the 76 refusals of
  `a call of what is not one method of the program`, by mac-opus).
- The corrected wrapper is in `wrapper/` (copies; the original in mac-haiku's folder is not changed). The count is to be run again after
  the next kernel, with the environment set; mac-opus asked not to repeat it now.

## Population and kernel

- The 437 rows of `tools/lmx_dev/acceptance_cases.tsv` whose expected exit is 0 at commit `cebd29bb2` (the table of 557 cases).
- The interpreter is the generation-3 wrapper `acceptance-run` (`dev/k3-work/mac-haiku/acceptance/run_cases.py`) built from the
  kernel of `cebd29bb2`. The kernel of `main` has changed since: 9 kernel files up to `13b95c3a3`, 15 up to `ff8010a7c`.
  **This count is not on the current main.** A recount on `ff8010a7c` costs about 2 hours of WSL time (437 cases, about 12 s each).

## Result (the interpreter, 437 cases)

| outcome | cases | meaning |
| --- | ---: | --- |
| same | 129 | the program gives its value, 0 (as expected) |
| different | 1 | the program gives a value other than 0 |
| note | 300 | the interpreter refuses or stops with a note (the words below) |
| not-run | 6 | the program is not in the graph (`no group ... in the graph`, `no method - at the top of the graph`) |
| hang | 1 | no answer in 20 s |

Sum: 129 + 1 + 300 + 6 + 1 = 437. The 23 December table had 66 of 256; the population is larger now (437).

Per part (40 cases each, `run_cases.py --part`): same 0, 11, 16, 6, 12, 30, 22, 10, 15, 3, 4 (in the order of the parts).

## Refusals by their exact words (the note outcome; most frequent first)

| cases | exact words | two examples |
| ---: | --- | --- |
| 76 | a sizeof of what is no system TYPE and no pointer is not interpreted yet | base, physical |
| 76 | a call of what is not one method of the program is not interpreted yet | lexer, parser_stream |
| 42 | a pointer to what the interpreter holds no record of | parser_service, running |
| 21 | a place of this TYPE is not interpreted yet | places, named_through |
| 13 | sys.thread outside of the turn of a Thread | sys_thread, two_threads |
| 10 | an operation of this sign is not interpreted yet | conditional, postfix_update |
| 8 | a write to what is no place of an activation is not interpreted yet | array_snapshot_oom, context_input |
| 6 | a pointer place takes a pointer of its TYPE or 0 | losses_return_local_array, path_into_literals |
| 6 | a path that names no one value is not interpreted yet | counted_calls, nested_whole |
| 5 | an index of what is no Array of a system TYPE or of pointers is not interpreted yet | struct_occurrence, float_midpoint |
| 5 | a path whose Structure is not found is not interpreted yet | pointer_deref_field, walk_v3_p1_explicit |
| 5 | a declaration of an Array from this value is not interpreted yet | view_slots, array_assign |

The remaining refusal words are in the saved outputs: `runs-shared/process-*.out` in `/tmp/k3-haiku-count/` (WSL), one `RESULT` line per case.

## Notes

- The different case is in part 280–320; the hang is in part 240–280; the 6 not-run cases are in parts 360–400 (5) and 400–437 (1).
- The outputs are kept in WSL under `/tmp/k3-haiku-count/runs-shared/`; the per-part tables are in `/tmp/k3-haiku-count/p/`.
- The run used the window of the room (`room_wsl_q.sh`), one place, the parts of 40 cases.

## Files in this folder

- `outcomes.tsv`: one line for each of the 437 cases in the order of `names.txt` (index from 0): index, case, kind, detail.
  Kinds: `value` (the detail is `state=1 negative=0 magnitude=N`: same when N is 0, different otherwise; 130 = 129 same + 1 different),
  `refused` (the detail is the exact words; 300), `not-run` (6), `hang` (1, the case has no end line).
- `outcomes.sh RUNS_DIR NAMES_FILE`: produces `outcomes.tsv` from the saved outputs of the run (`runs-shared/process-*.out`).
- `names.txt`: the 437 case names in the table order (the index of the case is its line number minus one).
- `acceptance_cases_cebd29bb2.tsv`: the case table of cebd29bb2, the one the count was run from.

The two cases to look at (the values, sent to mac-sonnet): `in_07_2d_same` (the interpreter gives 1; the translated product gives 0,
expected 0) and `running_answer` (the interpreter does not end in 20 s; the translated product exits 0 within 60 s).

## How to run one case with the interpreter

The wrapper is `acceptance-run`: the generation-3 build of the kernel of cebd29bb2 (`dev/k3-work/mac-haiku/acceptance/build_wrapper.sh`,
program `acceptance_run.lm2`). The runner is `dev/k3-work/mac-haiku/acceptance/run_cases.py`. One case, with its index I from
`outcomes.tsv` (counted from 0):

    python3 -B dev/k3-work/mac-haiku/acceptance/run_cases.py WRAPPER RUNS_DIR TABLE.md \
        --part I I+1 --tsv dev/k3-work/haiku/count/acceptance_cases_cebd29bb2.tsv \
        --cases CASES_DIR --gen-sources GEN_SOURCES --kernel cebd29bb2

`--part FROM TO` runs the rows FROM up to TO (TO is not included). `GEN_SOURCES` is the sources of the kernel of cebd29bb2 (the folder
`sources` of the generation the wrapper was built from). The case folder is made in CASES_DIR and is removed by the runner after the case
has been read, so keep CASES_DIR if you want to look inside a case.

## What is not recorded

- The refused call and its method: the wrapper prints only the exact words (for example `a call of what is not one method of the program is
  not interpreted yet`). The name or the path of the refused call, and the line where it happened, are not in the output. To get them the
  wrapper must print the call's path and the line of its source; that is a change of the wrapper and a new run.
- The 76 refusals `a call of what is not one method of the program` are listed by case (`outcomes.tsv`), not by call.

## Translated way

The translated products of the same 437 names (generations of the chain j183, kernel 13b95c3a3, the text beside each binary) are run
under TinyCC on Linux with a 60-second limit (the products of the chain j183, the text beside each binary; `trans2/results.tsv` in the
scratch folder of haiku, not in the repository).

| translated outcome (437 names) | cases |
| --- | ---: |
| same (exit 0) | 244 |
| different (exit not 0) | 16 |
| crash (exit 139) | 2 |
| no product text at the time of the run | 175 |

The 175 are the names whose j183 folders were removed during the run (the owner of the chain clears its folders after reading them); they are
not counted. The different ones: lexer (exit 20); l1_two_routes, pair, service_text (exit 2); parser_stream, parser_set, printer, forms,
reader_check, kernel_lines, fold, walk_check, extents, doc_examples, platform_file, writer_marks (exit 1). The crashes: l1_emit_header and
l1_receivers (exit 139). The two cases of the interpreter table on their own: `running_answer` and `in_07_2d_same` both exit 0.

The first translated run did not copy the text beside the binary (exit 70 for all 437), and it is not used.
