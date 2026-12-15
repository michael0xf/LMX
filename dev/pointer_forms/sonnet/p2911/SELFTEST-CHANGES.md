# Plan 29.11 step 1: what changes in the self-tests and in the controls before the build

Sonnet, 2 December 2026. Rule: `design/revision-20261201/STEP1-REDECLARATION.md` ("Тексты, которые меняют исход"). A check of the old rule would
expect the refusal; a check of another property that duplicated a declaration in passing is rewritten to an assignment, its expectation unchanged.

Search: every program written as a string in `tests/dyn` of the stage `l14d` (206 files; the consecutive `fputs` of one file are joined, 24 programs
of several lines), by indentation level (`scan_dups2.py`, scratchpad of the session). Two programs declare a variable twice on one level; no check in
them expects the old rule.

| self-test (row of the suite) | text | change | why |
| --- | --- | --- | --- |
| `graph_call_frames` (`cf_frames_check`, method `cf_seq_actual`) | `int: cf_actual_value bump()` twice | the second becomes `cf_actual_value := bump()` | the check is about an actual that is a call, not about a repeated declaration; the old rule made the second one the former place, an assignment does the same. Expectation unchanged |
| `graph_fn_data_typed` (`fd_merge_*`, sub `MergeWork`) | `@: merged merge(M; N)` then `@: merged merge(M; N; M)` | the second becomes `merged := merge(M; N; M)` | the check is about the merge of typed Values; both forms were accepted by `l14d` (probe `m1`/`m2`, exit 0). Expectation unchanged |
| controls `L09_method` | `@: ptr First` then `@: ptr Second` | the second becomes `ptr := Second` | the control is about `@: ptr method` and the call `ptr()`; on `l14d` the assignment form gives `int: seen 42` (probe). Expectation unchanged |

The texts of the frontend are not changed by a test: no self-test, set row or document depends on the message `the name %s is declared twice`.

## Other texts the scan finds, for Opus to rule on (not touched here)

Program files (`.lm2`, `.lm3`) of `docs`, `dev/pointer_forms`, `dev/leaf_writer/sonnet`, `tests` (outside `history`), `selfbuild/tests`, `dev/test_migration`:

- `dev/test_migration/helper/path_step/declare_merge.lm2` is in the eight of the design. The same folder holds the cards of Haiku:
  - `haiku/batches/s1/selfbuild/tests/os/os_unselected_invalid.lm2`: two `@: os_one_case (...)` in the UNSELECTED branch `default:` of an `os:`; the file's own rule
    (the author, 2026-10-23, `LMX_blog`) says an unselected branch is never read, and the expectation is exit 7 from the `win:` branch. The builder pass
    therefore does not look into the branches of an `os:` Frame (`lm_graph_platform_switch`): the builder does not know the target. A duplicate inside the
    SELECTED branch (`os_duplicate_refused.lm2`, expected a refusal "said by the translation") is then refused by the translation, not by the build.
  - `haiku/batches/s2/selfbuild/tests/os_twins/forward_header_unit.lm2`: a forward header and the definition of `os_twice_case` at one level (two `@: os_twice_case (...)`);
    it lies under `selfbuild/tests` (legacy) and `tests/l2/history`. Under the rule it is a second declaration; whether a forward header is another form is a question of the norm, not asked here.
  - `haiku/part6/attempts/g4/receiving_group_roles.lm2`: `int: effects 0` twice in one Structure (an attempt, not a card of the current set).
- `selfbuild/tests/dyn/structure_path_write.lm2`, `var_own_repeat_receive.lm2` (more than 20 lines): old tests of the rule "a repeat is the former place" (legacy `selfbuild`).
- `tests/lmx_link_revision/src/005_duplicate_variable_rejected.lm3` (`Owner:` with `int: x 1`, `int: x 2`) is the case the pass is written for: "duplicate variable declaration x at the same level", phase "frame declaration analysis".

## The frontend (`l2trans` graph route)

`l2_frontend_graph.lm2` (translates `lmx_clock`, `lmx_process_deadline`, `lmx_schedule`; no other module reaches it). `lm_compiler_graph_collect` numbers the blocks of a function
(the body 0, then each `if` and `else` body in written order) and keeps the block of each own place (`scope`); a name declared twice in ONE block is refused ("declared twice on
one level"). Resolution (`lm_compiler_graph_place_in`) takes the place of the innermost block first, then the places of the blocks around it, then a formal: CODE is nested in DATA,
a local named like a formal shadows it. The three modules do not shadow anything and declare no place of an inner block that is used outside it (read by indentation), so
their translation is expected to be byte-identical: the build output of those three `.lm1` against `l14d` is the check. Not exercised before the build: the hosted frontend is linked by the build only.
