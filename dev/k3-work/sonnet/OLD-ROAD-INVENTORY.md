# The old road in `kernel/`: who still names each file (sonnet, 21 December 2026)

Nothing is deleted. This is the inventory Opus asked for before step 2. The tree read is `origin/main` of 21 December (the tree that holds my
shared folder's files only where they are published). The method, so that a number can be re-derived:

- **Names.** A module is a line `Name:` at column 0 of a kernel file. A file "names" another where a line that is no comment holds `Module\`
  (a call or a path). Comment lines are not counted (the first count, with comments, gave false referrers: `walk.lm2` names `Expression` in
  prose). Strings that spell a path (`"Lowered\\arena_…"` in `lower_ref.lm2`) are listed apart.
- **The unit.** `dev/k3-actors/coder/first-native/unit_reach.py` over the C of generation 2 of my last run (de0345eb4 + folder): 70 files
  reached, 47 not; 1188 of 2495 methods are in the unit.
- **Tests and natives.** Every `tests/*.lm2` that names the module outside comment lines. The natives that stay are the eleven of
  `tools/lmx_dev/natives_by_tool_wsl.sh` (mail, executor, executor_mail, thread, running, callback, collect_current, ownership, thread_leave,
  running_message, child). The bootstrap's case table (`lmx-dev/bootstrap/check_kernel_draft.py`) and `tests/MIGRATION-STATE.json` name the
  old tests too (see 5).
- Nothing outside `kernel/` and `tests/` names these files: `tools/lmx_dev`, `recipe.lm2`, `tool-program.lm2`, `module-ledger.json`,
  `bootstrap-check.json`, `cases/` hold none of the module names below (the ledger's `lower` is another file, `l2_frontend_lower`).
  Not looked at: the mirrors and manifests that Opus keeps (`kernel-draft`, `redesign/astra/kernel-draft`, the alignment and restoration
  manifests): they name files by path and must be read at the deletion.

## 1. Leaves now: nothing live names it, in the kernel or in a native that stays

Every kernel file that names these is itself in this list (checked as a closure: a file stays out of the list as soon as one live file names it).

| file (module) | methods in the unit | kernel files that name it | tests that name it |
| --- | --- | --- | --- |
| `lower.lm2` (Lower) | 0 of 51 | lower_call, lower_callback, lower_ref, lower_synth, lower_unit, translation | lower_case, lower_draft, walk_check |
| `lower_call.lm2` (LowerCall) | 0 of 27 | lower, lower_ref, lower_synth, lower_unit | frame_name_check |
| `lower_callback.lm2` (LowerCallback) | 0 of 3 | lower, lower_unit | - |
| `lower_control.lm2` (LowerControl) | 0 of 3 | - | lower_control_roundtrip |
| `lower_ref.lm2` (LowerRef) | 0 of 51 | lower, lower_call, lower_callback, lower_unit | - |
| `lower_synth.lm2` (LowerSynth) | 0 of 5 | lower, lower_callback, lower_ref | - |
| `lower_unit.lm2` (LowerPlan) | 0 of 24 | lower, lower_call, lower_ref, translation, translation_worker | lower, lower_case, lower_draft, lower_run, translation_result, translation_result_invalid |
| `translation.lm2` (Translation) | 0 of 7 | translation_worker | lower, lower_case, lower_draft, lower_run, registry_check, translation_result |
| `translation_worker.lm2` | 0 of 3 | translation_service | - |
| `translation_result.lm2` | 0 of 1 | translation_worker | translation_result_invalid |
| `translation_service.lm2`, `translation_packet.lm2`, `translation_map.lm2` | 0 of 9, 3, 8 | translation_packet (service, map) | translation_service, translation_service_mail, translation_service_start, translation_packet_owner, translation_packet_smoke, translation_map |

The tests of this list that go with it: `lower`, `lower_case`, `lower_draft`, `lower_run`, `lower_control_roundtrip`, `frame_name_check`,
`translation`, `translation_result`, `translation_result_invalid`, `translation_map`, `translation_packet_owner`, `translation_packet_smoke`,
`translation_service`, `translation_service_mail`, `translation_service_start`, and their reference texts (`lower-*.txt`, `translation-*.txt`).
`registry_check` and `walk_check` do not go with it (below).

**What stops a plain deletion of section 1 (four things, each a small piece of mine):**

1. `lowered.lm2` (Lowered, 0 of 4 in the unit). Named by `lower_ref`/`lower_synth` (by strings: `"Lowered\\arena_to_ref_lmx\\record"`,
   `…\\arena_key_pointer_to_int\\row`, `…\\reference_to_ref\\bridge`, `…\\offset_levels_count_to_ref_lmx\\array`) and by two tests:
   `lower.lm2` (old) and **`callback.lm2`, a native that stays** (`Lowered\reference_to_ref\bridge` and `Lowered\arena_key_pointer_to_int\row`
   directly). So two members are alive; `offset_levels_count…\array` is the old copy of `Arrays\offset_levels_axes_count…\array` and
   `arena_to_ref_lmx\record` belongs to the old lowering. Move: the two live members to the file of their component (`callback.lm2` /
   `records.lm2`), then `lowered.lm2` leaves with the others.
2. `callback.lm2` (Callback, 6 methods, not in the unit) is named only by `lower_callback` in the kernel. Its test `callback` stays (a native
   that stays): the component is "ahead" (fable's state 2), so the file stays; only the lowering that used it leaves.
3. The shells `translation_service/packet/map/worker` and `parser_service` (fable_pc's decision 9: old road) use the mail and the executor, and Haiku's table 3
   (`BOOTSTRAP-USERS-20261220.md`) counts 44 methods of staying components that only they and their tests call by path; seven of them have no
   test outside the shells, two have no caller at all (`Deliver\arena_postman_letter_destination_donor\send`, `Post\arena_box_model_match_result\select_owned`).
   Decision 10: those get a test of their own before the shells leave. I do not remove the shells before that list is given.
4. `walk_check.lm2` (a test of the walk) names `Lower` and `Expression`: it moves to `WalkText` first, as Opus said, then it stays.
   `registry_check.lm2` names `Translation`, `Binding`, `OperatorRegistry`: it is a test of the old registry, goes with `operator_registry` (section 2).

## 2. Waits for bridge 2 (Haiku): the writers still read the binding log

| file | methods in the unit | live kernel files that name it | tests |
| --- | --- | --- | --- |
| `binding.lm2` | 50 of 175 | l1_callee, l1_emit_expr, l1_emit_stmt, l1_unit, (+ the old chain: binding_control, expression, extent, operator_registry, typing). fable's table 2 also counts `sys`, `translator`, `builder`, `l1_state` (1 each, a record or a path): my comment-free count of `Binding\` finds none of them, so that line of hers needs a second look by whoever does bridge 2 | 22 tests (binding*, data_contract, definition_*, flat_unit_probe, forms, l1_binding_jump, l1_callee, l1_control_flow, l1_emit_fn, l1_unit, onepass_check, registry_check, s3a_machine, …) |
| `binding_control.lm2` | 2 of 2 | binding, l1_emit_stmt | - |
| `expression.lm2` | 0 of 81 | **walk** and **unit** (not the methods: `Expression\kinds\*` and `Expression\sorts\value`, constants, 60 lines in the walk), extent, operand, typing | binding_draft, data_contract, onepass_check, walk_check |
| `extent.lm2` | 0 of 9 | binding, typing | - |
| `typing.lm2` | 0 of 60 | extent only | binding_draft, data_contract, expression |
| `operator_registry.lm2` | 0 of 9 | binding, expression, operand | names_index, registry_check |
| `l1_callee.lm2` | 6 of 7 | l1_emit_expr | - |

Before `expression.lm2` can leave: its constants `kinds` and `sorts` (a group of literal places each, the walk names them 60 times) move to
the file that names the signs, `operations.lm2`. That is mine and is independent of bridge 2. `typing`, `extent` and `operator_registry` then
leave together with `binding` (their only live referrer).

## 3. Stays (live, named by the walk or the reader; the old name stays only until its component is named)

`static.lm2` (Static: 30 of 40 in the unit; `walk` and `fold` call `promoted`, `arithmetic`, the operator codes), `operand.lm2` (3 of 6; `operations`
names it), `modifiers.lm2` (1 of 5; walk and unit), `operations.lm2`, `fold.lm2`, `literal.lm2`, `admission.lm2`. These are in fable's table 2
("mixed": the reached methods move to the file of their component). Not part of this step.

## 4. Waits for another bridge

- `parser.lm2`, `fields.lm2` (75 methods, named by `parser` only), `parser_service.lm2`: P0 waits for the port of Mix and bridge 5. `parser_service.lm2`
  (9 methods) is named by **`sys.lm2` (`fromLmx`) and `executor.lm2`** in the kernel and by 28 tests, which read their sources through it. `sys.fromLmx`
  can read by `L1Graph\arena_bytes_count\read` the way the stub does (mine, small); `executor.lm2` names it once (to read a text); the 28 tests are the
  switch of the readers' tests (Haiku's).
- Small files with no live caller and no native: `actual_attempt.lm2` (8 methods; named by none: part of the first-build calls?), `array_commit`,
  `cdoor_records`, `frame_types` and `syntax_graph` (only the test `repair_graph`, a test of the old "repaired graph contract"). I do not know whether
  they are "component ahead" or old; I leave them to your list.

## 5. What else the deletion touches (all outside `kernel/`)

- `lmx-dev/bootstrap/check_kernel_draft.py` (the case table: `lower_control_roundtrip`, `lower_draft`, `lower_run`, `lower_case`, `registry_check`,
  and `lower_case` as the "translator program" of the acceptance, lines 1107-1225), `lmx-dev/bootstrap/batch_fork.py` (the family `lower*`),
  `lmx-dev/bootstrap/tests/test_batch_fork.py`, `tests/test_atomic_driver_policy.py`: these name the old tests. They are the bootstrap's; they change when the
  tests leave.
- `lmx-dev/kernel-3/tests/MIGRATION-STATE.json` names `lower_control_roundtrip`, `lower_run`, `translation_service_start` by path.
- `layout.lm2` holds the records of the old road (fable: `Binding` 30 lines, `Expression` 6, `Typing`, `Lower`, `LowerRef`, `LowerPlan`, `Parser`): they leave
  with their files; mine, with the files.
- `tools/lmx_dev/natives_by_tool_wsl.sh` names the natives that stay: unchanged.

## 6. Order I propose (each step: generations equal, and the natives of the rest equal before and after by `natives_ba.sh`)

1. `walk_check` to `WalkText`; `Expression\kinds/sorts` to `operations.lm2`; the two live members of `Lowered` to their component; `sys.fromLmx` by `L1Graph`.
2. The old lowering leaves with its tests: Lower, LowerCall, LowerCallback, LowerControl, LowerRef, LowerSynth, LowerPlan, Lowered, and Translation (+ `TranslationResult`,
   `TranslationWorker`): 11 files, 12 tests, their reference texts. The bootstrap's case table and `MIGRATION-STATE.json` lose the names (their owners).
3. The translation shells (service, packet, map) and `parser_service` after Haiku's list of the methods that need a test of their own.
4. Binding, BindingControl, Expression, Extent, Typing, OperatorRegistry after bridge 2.
