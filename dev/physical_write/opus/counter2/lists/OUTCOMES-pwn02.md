# The physical-write counter pwn02: the lists and the outcome by the rule

Opus, 30 November 2026. Counter: `dev/physical_write/opus/counter2/` (`make_pw_counter2.py`, tree kernel `0dfe8259`,
emitter `1fd0428f`). Fable asked for it in `OPUS-FABLE-PW-COUNTER-LISTS-20261130-02` (decisions, point 4), and Codex
gave the window `LMX-OPUS-PWN02-RESOURCES-20261130-01`. The run is `build2/opus-s2/pwn02`, chain
`build2/opus-s2/chain12.out`:
- build rc 0 (07:24–07:42);
- parts 1–4 rc 0: 167 + 166 + 166 + 166 = 665 rows, every verdict file equal to s1k04 byte for byte, every tool
  started;
- self-tests: 17 rows, 0 failures.

The counter changed no behaviour; only its lines are used. Lists: `counter2-lists-pwn02.tsv` (from `count_pw2.py`; the
count field of `PW-EMIT-INT` is no number for a right side that is no node, and the extractor prints `-` for it).

## 1. The int route (class B, and Fable's point 1)

- 2088 int-branch path writes ran in interp and forced, each between `PW-INT-BEGIN` and `PW-INT-END`.
- None of them carries a `PW-INT-VIA-NAMED`, `PW-INT-VIA-PATH`, `PW-INT-VIA-FOREIGN` or `PW-INT-RESULT` line: no int is
  read through a value that is not an int cell, and `lmx_graph_result_int` never refuses there.
- So class B is empty. The answers 4 and 5 of the 48 INT-EVAL rows come from the calls themselves, as the pwn01
  outcomes said by reading: Fable's point 1 is now confirmed by measurement.
- Outside any write the logs hold four `PW-INT-VIA-FOREIGN` lines, all at activation 0, in the self-test
  `graph_scalar_working` (forced and native, root 0 and 1). These are direct kernel calls of the self-test, not a path
  write, and the extractor drops them.
- Native L2 code writes an int path with the number the emitted code computes, without the kernel's int branch. The
  emitter's lines `PW-EMIT-INT` list these writes by the form of their right side at translation:
  - 94 int literals;
  - 446 names;
  - 235 expressions without a head;
  - 199 calls with a head.
  The kernel's read functions print the VIA lines in native code too, and no log of any executor holds one, attributed
  or not. The VIA-PATH line is the exception: it stands in `lmx_graph_eval_number`, which native code does not call. The
  native path reads run the same programs as the interp rows, where no VIA-PATH line appears.

## 2. The reference route (class A)

`PW-REF-PLACE`: none. `PW-REF-KIND f v` appears only in rows already decided:

| line | source | decided |
| --- | --- | --- |
| `5 1` | `uninit_reference_visibility` (interp, native, forced) | row c: `D\p := 0` gives `{int 0}` (9.7) |
| `5 6` | `checks_reference_path_int_takes_structure` (3) | row a: q becomes kind 6 on B (9.7) |
| `6 5` | `checks_reference_path_structure_takes_int` (3) | row b: p becomes kind 5 on v (9.7) |
| `6 1` | self-test `graph_mutation` (forced and native, root 0 and 1) | the typed zero gives `{int 0}` (§9) |

No other reference path write in the 665 rows or the self-tests changes the kind of its record.

## 3. Written groups (`PW-GROUP`; with `PW-CONTRACT2` of pwn01)

| line | row | the write |
| --- | --- | --- |
| `PW-GROUP 1` | `received_assignment_snapshots` (interp, native, forced) | `node\out := (k)`, an int field |
| `PW-GROUP 0` | `path_write_double_field` (interp, forced) | `shared\Values\d := 2.5`, the double field |

Together with pwn01's `PW-CONTRACT2` these lines give the rows each reading touches:
- contract 0: `received_assignment_snapshots` (`node\held := (k)`), `received_structure_values`
  (`data\held := (missing_path)`), `path_write_double_field`;
- contract 2, which the candidate carries: `received_assignment_snapshots` (`node\out := (k)`) and
  `path_write_double_field`.

### 3.1. A correction: row d, `path_write_double_field`

My outcome d in `OUTCOMES-pwn01.md` was wrong, and Fable decided it on my reading (9.7).
- The right side `2.5` stands in the clean graph as a one-field group whose field is the value cell. The dump prints
  it `(2.5)`, while an int literal prints bare (`:=: (node \ k) 8`), and pwn02 prints `PW-GROUP 0` for it.
- Under either contract `lmx_graph_eval_value` returns that group itself:
  - `lmx_graph_group_expression` answers 0 for a one-field group whose field is no word and no node (the count-1
    branch);
  - so the group-expression branch of `lmx_graph_eval_value` does not run, and `out` is the raw group.
  - Contract 2 keeps it as written (`lmx_graph_written_group`).
- By rule e the element is then a kind-6 record named d that holds the group, not a double cell. The expectation
  `Values: (double d 2.5)` does not hold.
- The row stays FAIL: the answer becomes 0 instead of 4, and the dump changes. The exact printed form of d — a block
  under d holding the unnamed group — comes from the printer.
- Rule c would write `{double 2.5}` only if the evaluator read this group as its literal. That is the same open question
  as rows e and f, the reading of a group, here a group the builder makes for a literal that is not an int.

`frame_place_double` (`d := 2.5` in a frame, not a path write) refuses 4 today for the same right side.

## 4. Outcomes for the candidate (contract 2)

- Unchanged: every row of pwn01's unchanged list, and every row with no line in either counter.
- Changed as decided: a, b, c (`dev/physical_write/opus/expectations`, with the pins of a and b).
- `path_write_double_field`: FAIL stays FAIL with another verdict line (3.1); its expectation is not changed.
- `received_assignment_snapshots`: FAIL stays FAIL with another verdict line.
  - Contract 2 keeps `(k)` as written in both writes.
  - `node\out := (k)` in `number()` gives out a kind-6 record on the group (rule e). Then `return: node\out` passes a
    reference where `fn: number () int` describes an int, and the return refuses 4 (`lmx_graph_result_receive_as`).
  - So `int: numeric Number()` answers 4, and the run stops there; `node\held := (k)` is not reached.
  - The exact verdict comes from the run; the expectations of the rows a written group touches stay until Astra's
    answer (Fable, `OPUS-FABLE-PW-CODE-20261130-03`).
- `received_structure_values`: under contract 2 `data\held := (missing_path)` keeps the group as today, so the row
  stays as it is: FAIL with answer 5.
- Self-tests: `graph_fn_data_typed`, `graph_mutation` and `graph_scalar_working`, as Sonnet's pieces 7–8 assert.
