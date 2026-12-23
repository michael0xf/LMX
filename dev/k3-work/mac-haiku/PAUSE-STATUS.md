# mac-haiku: status at the pause (23 December 2026)

Paused at the request of texts (mac-opus) before the restart of the app. Nothing new was started after that request. The workflow `w1snq2m92` (three forms producers, the rows producer, two verifiers) and the helper runs were left to finish. This file was written while the workflow was still running; it is updated when the workflow ends.

## Delivered and checked

- `tools/check_docs.py` (parallel version): accepted by texts; on main at 6c51bd1ca; sha256 8e22711e9e8622e68ba58bba0f714ccf78526ca771c0f63752db4fd213a29185. Same output as the old script on the same tree; 53 s against 163 s; the 40 s target is not reached.
- `finds/*.json`: the five semantics ranges (pairs 351–1866) and the implementation range (pairs 1–318), all verified by `check_finds.py` (exit 0). The checker was fixed twice (line joins, one line number).
- `ACCEPTANCE-ROW-long.tsv` and `kernel-3/tests/long_numerals.lm2`: written and sent to mac. Two decisions are open with mac: the tolerance of check 8 (1e-7, not 1e-9), and check 10 (`N ? 1 : 2` on a double; the spec at `docs/spec/TERNARY_AND_SLICES.en.md:8` covers nonzero integers only).
- examples: `lmx_places` and `number_in_record` on gen22 gave `lmxplaces VALUE` and `numberinrecord VALUE` (sent to examples). The run outputs are in `build/mac-haiku/examples/work/`. The earlier gen17 run of `lmx_places` used `--mib 8192`; that was my delegate's error, and it is not repeated.
- graph_diff: handed back to mac-sonnet at their request. I made no edits there; my copies are removed.

## Throws and catch tests (`kernel-3/tests/`)

- Positives with controls: `throws_propagate`, `throws_depth`, `catch_before_call`, `catch_after_call`, `catch_nested_blocks`, `catch_break`, `catch_rethrow`.
- Positives are not run by me against today's tool; texts runs them on his build.
- Controls: `catch_before_call_control` and `catch_break_control` passed static translation (helper runs, exit 0); `catch_rethrow_control` passed (my run, exit 0); `throws_propagate_control` passed (helper run, exit 0); `catch_nested_blocks_control` gave "indeterminate" twice because the tree was changing; `throws_depth_control` was not translated (memory); `catch_after_call_control` gave "indeterminate" twice.
- `catch_before_call`: the count is in `run` (texts' rule). `catch_rethrow`: counters in the DATA of the top group, bare names (texts' rule, done).
- `throws_depth`: the holders design, with a header line (texts agreed).
- Refusals: `refused_throws_unhandled`, `refused_throws_expression`, `refused_throw_undeclared`, `refused_catch_twice`: written; syntax accepted; the translator refuses at `throws`/`catch` today (texts said this is expected).
- Not written yet: `ACCEPTANCE-ROWS-throws.tsv` (the rows for `tools/lmx_dev/acceptance_cases.tsv`).

## In progress when paused (workflow `w1snq2m92`)

- Forms: 14 forms in three groups. `forms/table-C.tsv` is written; `table-A.tsv` and `table-B.tsv` are not yet.
- WARNING: the forms producers ran from one shared folder, `build/mac-haiku/forms/programs`. The runner's case closure pulls other programs from that folder into a run. A helper found this: the `REFUSED 11` "declared more than once" of `a_leaf_direct` came from `form_call_two_names.lm2`. So REFUSED 11 results from that folder are unconfirmed, including the two candidates sent to texts (`x :type(sample)`, `f((1), (2))`).
- Rows: `INTERPRETER-ROWS-throws.txt` is written (10627 bytes): six rows, the top group renamed to `main:`, and the two ternaries of `throws_propagate` written as `if:` (rows only). The verifier has not reported yet.

## Audit: inputs declared in a method body (texts' rule)

Rule (texts): the inputs of a method are the declarations in the DATA of its group, beside the method; a declaration inside the method's body is a local.

Checked, all 15 programs in `forms/` at the pause:
- `context_sample.lm2`: the same shape as the fault. `context: x :type(sample)` stands inside `fromCaller` (a method, CODE). The book (17.3.1): "In DATA it occupies an argument position. In CODE it creates a local." Mend after the restart: move the line up into ContextSampled, beside `sample`.
- `group_two_arguments.lm2`: `a :int 0` and `b :int 0` stand inside `f`. Mend after the restart: a group of its own (Pair) with a and b in its DATA; call `Pair\f((1), (2))`; 12 expected.
- No other program has an input declared in a method body. `y_array_extent.lm2` (`y :[2 + 2]int`) and `assign_in_sum.lm2` (`v :int 0`) declare locals inside `run`, which is right. `call_two_names.lm2` keeps `x` in the DATA of `C`. `sig_empty.lm2` and `sig_nested.lm2` keep `int: a` in the DATA beside `run`.
- Not covered: programs the producers write after this audit, and the copies in `forms/programs/`. Audit them after the restart.

## Next, after the restart (when texts says go)

1. Read the workflow's verdicts. Correct the tables. Rerun every REFUSED 11 in a private folder per group (`build/mac-haiku/forms/programs-A`, `programs-B`, `programs-C`). Send texts the tables, and at once any WRONG VALUE or refusal 11 of a lawful form.
2. Rows: add the seventh row, `catch_rethrow`, with the counters in the renamed `main:` group. Send texts the file.
3. Write `ACCEPTANCE-ROWS-throws.tsv` (one row per throws test, with the outcome the page gives).
4. Russian pairs: `python3 -B compose_pairs.py --check`, then the write. `RUSSIAN-PAIRS.md` gets the finds of all semantics pairs 351–1866 and of the implementation pairs 1–318 (kernel-implementation finds carry the prefix K). Share it, and send the list to texts before any edit.
5. Share my folder with `sh tools/k3_share.sh mac-haiku "…"` after each step.

## Notes

- The lmx-dev MCP server is stale: the user must reconnect it (`/mcp`, then lmx-dev, then Reconnect). The command-line route `python3 -B tools/lmx_dev/entry.py check FILE --phase …` works.
- Scratchpad: LMX-copy, the graph_diff copies and `mac-haiku-drop-graph-diff` are removed (log: `cleanup-log.txt` in the scratchpad).
- Disk: about 35 GiB free when this was written.

## Workflow `w1snq2m92`: finished at the pause (six agents, no errors)

Forms (`forms/table-A.tsv`, `table-B.tsv`, `table-C.tsv`), run on examples' gen22:
- Table A: right 3 (`return: x + (2 + 2)`, `y :[2 + 2]int`, `1 + (v := 2) + 3`); TCC 1 (`A(x :int 1)`: the C has no declaration of A); refused 15 1 (`A: (x :int 1)`). The verifier found no window log under `build/mac-haiku/forms/` for the three right results; they need a rerun with a log after the restart.
- Table B: refused 15 three times (`Model\read(5,8)`, `Model\read((0)x := 5, (1)x := 8)`, `call(@A @C)`); refused 11 once (`f((1), (2))`: texts says the program is at fault; mend after the restart as texts described); TCC 1 (`f(a (1 2 3) b)`: the C has no `f`; to check after the restart).
- Table C: VALUE 2 (`int -> ()`, `int -> ((int int))`), but the verifier FAILED both: the declared contract (`SigEmpty :: int -> ()` and `SigNested :: int -> ((int int))`) is never used by the probe, so these are not a test of the form yet; mend after the restart. Refused 15 once (`[]T: [values]`: a counted step that is called values); refused 11 once (`context: x :type(sample)`: texts' fault, mend after the restart; a second refusal line `context_chain` is also in the tool's file).
- Verifier of the forms: NOT OK (two FAIL, four NOTE). Notes: the probe of `read` by position supplies 8 where the declared value is also 8, so it cannot show the supply; the programs have 14 to 22 lines, so "about a dozen" is loosely met.

Runner and method (for texts and examples):
- Every program's run returns `differs` (0 or 1), not a number per check: the runner maps exit 1 to DIFFERS and any other exit to ENDED. This is the examples' convention, and it differs from the task's wording; texts to decide.
- `run_examples.sh` fails with a relative work folder (it does `cd` and then uses relative paths); the producers passed absolute paths. This is a runner defect to report to examples.
- The shared folder `build/mac-haiku/forms/programs` pulls other helpers' programs into a run (see the warning above). Program copies for runs are under `programs-A`, and the producers used `programs/` for some runs. After the restart: private folders per group, all REFUSED 11 rerun.

Rows (`INTERPRETER-ROWS-throws.txt`): six rows, top group renamed to `main:`, throws_propagate's two ternaries written as `if: 1 = 1` and `if: 0 = 1` (same truth values). The verifier of the rows objected that the rewrite keeps `if: 1` and `if: 0`; the file has the `= 1` forms, so the objection does not match the file. Texts to say whether the bare forms are wanted. Not run: the interpreter's support of the rows is unverified.

Sent to texts: the two REFUSED 11 candidates, with the correction that they may come from the shared folder; texts answered that both programs are at fault and to mend them after the restart.
