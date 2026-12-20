# Bootstrap users: three tables

Read-only search, 20 December 2026. Source: shared checkout `C:/Nyasha_Planet/LMX`, branch main. File lists are `git ls-files` (main). Counts and lines are `git grep` over tracked files; at the start of the search the only modified tracked file was `dev/k3-actors/fable/BOOTSTRAP-LEAVES-20261220.md`, which no pattern here touches. Nothing was edited, built or run.

Conventions: a group is a column-0 `Name:` line. `include:` directives and `end: Name` closers are not groups and are not counted. `\bName\b` is a case-sensitive whole word. Counts are matching lines per file, comments included. `lmx-dev/old/` is not searched.

## Table 1. The old road and its tests

Scope A: the 23 files of `lmx-dev/kernel-3/kernel/` whose names begin with binding, expression, typing, static, lower, translation or parser, plus `l1_callee.lm2`. No `p0*.lm2` file exists in `kernel/`. `k` below means `kernel/`, `t` means `tests/`.

### 1A. Scope-A files: groups, other kernel files naming them, tests naming them

| Scope-A file | (a) top group | (b) other kernel files naming the group: file (lines) | (c) tests/*.lm2 naming the group: file (lines) |
|---|---|---|---|
| binding.lm2 | Binding | binding_control (6), builder (1), expression (48), extent (18), l1_callee (2), l1_emit_expr (13), l1_emit_stmt (4), l1_state (1), l1_unit (1), layout (30), lower (63), lower_call (14), lower_callback (1), lower_ref (71), lower_synth (4), lower_unit (5), operand (1), operations (2), operator_registry (6), sys (1), translation (8), translator (1), typing (64), unit (4), walk (28) | binding (18), binding_draft (14), binding_find_compat (12), binding_find_fault (6), binding_name_fault (5), data_contract (47), definition_collision_check (1), definition_unreached_check (1), expression (16), expression_draft (1), flat_unit_probe (6), forms (1), l1_binding_jump (6), l1_callee (5), l1_control_flow (6), l1_emit_fn (1), l1_unit (22), lower (3), lower_case (2), lower_control_roundtrip (4), lower_draft (1), lower_run (2), onepass_check (7), p0_colon (1), p6_binding_dump (1), registry_check (20), s3a_machine (6), static (1), typing (1), walk_check (2) |
| binding_control.lm2 | BindingControl | binding (1), l1_emit_stmt (1) | NONE |
| expression.lm2 | Expression | actual_attempt (1), binding (1), extent (15), layout (6), lower (139), lower_call (68), lower_ref (33), lower_synth (1), operand (2), operations (4), reader (1), translation (4), typing (109), unit (2), walk (59) | actual_attempt (1), binding_draft (20), data_contract (4), expression (39), expression_draft (1), lower (1), onepass_check (27), static (1), typing (1), walk_check (1) |
| typing.lm2 | Typing | expression (1), extent (10), layout (1), lower_ref (5), static (1), translation (1), walk (3) | binding_draft (1), data_contract (3), expression (1), lower (1), static (1), typing (1), walk_check (1) |
| static.lm2 | Static | binding (4), builder (1), expression (1), extent (14), fold (67), layout (1), lower (1), typing (27), walk (4) | expression (2) |
| lower.lm2 | Lower | layout (1), lower_call (34), lower_callback (1), lower_ref (28), lower_synth (17), lower_unit (5), translation (2), unit (1), unit_declarations (6), walk (8) | lower (1), lower_case (4), lower_draft (4), walk_check (1) |
| lower_call.lm2 | LowerCall | lower (21), lower_ref (9), lower_synth (3), lower_unit (8) | frame_name_check (6) |
| lower_callback.lm2 | LowerCallback | lower (1), lower_unit (2) | NONE |
| lower_control.lm2 | LowerControl | NONE | lower_control_roundtrip (5) |
| lower_ref.lm2 | LowerRef | layout (1), lower (25), lower_call (5), lower_callback (3), lower_unit (1) | NONE |
| lower_synth.lm2 | LowerSynth | lower (5), lower_callback (2), lower_ref (7), walk (2) | NONE |
| lower_text.lm2 | LowerOut | lower (153), lower_call (72), lower_callback (4), lower_control (4), lower_ref (55), lower_synth (29), lower_unit (77), tool (18), translator (30), unit (191), unit_declarations (8), unit_text (55), walk (139) | flat_driver (6), flat_unit_probe (6), forms (3), frame_name_check (3), l1_two_routes (48), l1_unit_file (4), lower_control_roundtrip (4), reader_probe (17), translation_result (2), walk_check (2), walk_shadow (31) |
| lower_unit.lm2 | LowerPlan | layout (1), lower (1), lower_call (7), lower_ref (1), translation (3), translation_worker (1), unit (1), unit_declarations (1) | lower (3), lower_case (1), lower_draft (2), lower_run (4), translation_result (5), translation_result_invalid (2) |
| lowered.lm2 | Lowered | lower_ref (4), lower_synth (1) | callback (2), lower (3) |
| translation.lm2 | Translation | translation_worker (6) | lower (1), lower_case (10), lower_draft (1), lower_run (1), registry_check (3), translation (14), translation_result (5) |
| translation_map.lm2 | TranslationMap | translation_packet (7) | translation_map (62), translation_packet_owner (1), translation_packet_smoke (1), translation_service_start (1) |
| translation_packet.lm2 | TranslationPacket | NONE | translation_packet_owner (4), translation_packet_smoke (2), translation_service_start (3) |
| translation_result.lm2 | TranslationResult | translation_worker (2) | translation_result (7), translation_result_invalid (6) |
| translation_service.lm2 | TranslationService | translation_packet (6) | translation_packet_owner (4), translation_packet_smoke (1), translation_service (15), translation_service_mail (14), translation_service_start (13) |
| translation_worker.lm2 | TranslationWorker | translation_service (2) | translation_worker (4) |
| parser.lm2 | Parser | fields (87), l1_graph (2), layout (1), parser_service (3), reader (16), scan (2), tool (3), translator (4) | binding (2), binding_draft (2), binding_find_compat (2), binding_find_fault (4), builder_pair (1), data_contract (2), definition_collision_check (3), expression (2), kernel_lines_check (4), lower (2), lower_run (2), onepass_check (2), p0_colon (6), p0_right_tail (6), p0_square_terminal (2), parser_output (55), parser_parallel (2), parser_random (6), parser_service (4), parser_set (20), parser_stream (19), printer (7), reader_check (2), reader_probe (1), registry_check (12), s3a_machine (5), syntax_check (4), translation (4), translation_service_start (6), walk_check (3), walk_shadow (2) |
| parser_service.lm2 | ParserService | executor (1), sys (1) | definition_collision_check (1), definition_unreached_check (1), flat_driver (1), flat_unit_probe (1), forms (1), l1_binding_jump (1), l1_callee (1), l1_control_flow (1), l1_emit_decl (1), l1_emit_expr (1), l1_emit_fn (1), l1_emit_header (1), l1_emit_stmt (1), l1_graph (1), l1_receivers (1), l1_state (1), l1_text (1), l1_two_routes (1), l1_unit (1), lower (1), lower_case (1), lower_control_roundtrip (1), lower_draft (1), lower_run (1), parser_random (1), parser_service (3), parser_set (1), printer (1), recipe (1) |
| l1_callee.lm2 | L1Callee | l1_emit_expr (2) | l1_callee (2) |

### 1B. Tests that name no scope-A group (all 79 files; 5 per row)

| Row | Files (tests/ names) |
|---|---|
| 1 | MIGRATION-STATE.json, acceptance.lm2, array_commit.lm2, array_snapshot.lm2, array_snapshot_oom.lm2 |
| 2 | array_snapshot_reason.lm2, arrays.lm2, base.lm2, binding-reference.txt, c_call_one_actual.lm2 |
| 3 | child.lm2, closure-entry.txt, collect_current.lm2, collision_assertions.lm2, conversion_table.lm2 |
| 4 | executor.lm2, executor_mail.lm2, expression-reference.txt, flat-places-entry.txt, flat-places.txt |
| 5 | flat_calls.lm2, forms-reference.txt, graph_dump.lm2, graph_tables.lm2, header-p0-expected.txt |
| 6 | header-p0-input.txt, l1_platform.lm2, lexer-reference.txt, lexer.lm2, literal_typed.lm2 |
| 7 | lower-array-actual.txt, lower-array-address-minimal.txt, lower-array-binding-minimal.txt, lower-call-groups.txt, lower-call-order.txt |
| 8 | mail.lm2, memory.lm2, name_identity.lm2, names.lm2, names_index.lm2 |
| 9 | orphan_carry.lm2, orphan_print_after_adopt.lm2, ownership.lm2, p0-colon-before.txt, p6_address_dump.lm2 |
| 10 | parser-output-reference.txt, parser-set-reference.txt, parser-set-skips.tsv, parser-stream-long.txt, parser-stream-reference.txt |
| 11 | physical.lm2, places.lm2, places_context.lm2, platform_file.lm2, printer-sources.txt |
| 12 | r0-entry.txt, r0-program.txt, r0-quick-entry.txt, r0-quick-program.txt, reader-numbers-reference.txt |
| 13 | reader-own-reference.txt, reader-probe-sources.txt, registry_check-reference.txt, repair_graph.lm2, running.lm2 |
| 14 | running_message.lm2, s3a-machine-reference.txt, static-reference.txt, test_file.lm2, thread.lm2 |
| 15 | thread_leave.lm2, tool_entry.lm2, translation-array-receivers.txt, translation-entries.txt, translation-library.txt |
| 16 | translation-program.txt, typing-reference.txt, walk-own-reference.txt, watchdog_join.c |

### 1C. Lines in `kernel/l1_*.lm2` for the binding log and L1Callee, and `atomic` in `kernel/*.lm2`

Patterns, case-sensitive unless stated: binding log = `Binding`, `binding_log`, `binding log`, `binding's log` (in `l1_*.lm2`); L1Callee = `l1_callee`, `L1Callee` (in `l1_*.lm2`); atomic = `atomic`, case-insensitive (in `kernel/*.lm2`).

| File:line | Pattern | Text (cut at 110 characters) |
|---|---|---|
| kernel/l1_callee.lm2:9 | Binding / binding log | result :@BindingResult 0 |
| kernel/l1_callee.lm2:39 | Binding / binding log | if: result = 0 \|\| result\noun != Binding\nouns\call \|\| result\kind != Binding\denotes\method |
| kernel/l1_callee.lm2:47 | Binding / binding log | if: result = 0 \|\| result\noun != Binding\nouns\name \|\| result\kind != Binding\denotes\structure |
| kernel/l1_emit_expr.lm2:43 | Binding / binding log | calls :@BindingWalk 0 |
| kernel/l1_emit_expr.lm2:94 | Binding / binding log | return: "a TYPE argument of sizeof is read by binding: with no binding log its class is not known,... |
| kernel/l1_emit_expr.lm2:103 | Binding / binding log | return: "the first actual of sys\\alignof and sys\\c\\zero is a TYPE in binding's log; this word i... |
| kernel/l1_emit_expr.lm2:1078 | Binding / binding log | bound :@BindingResult 0 |
| kernel/l1_emit_expr.lm2:1080 | Binding / binding log | bound := Binding\walk_slot_to_ref_result\result(calls, cell) |
| kernel/l1_emit_expr.lm2:1081 | Binding / binding log | if: bound != 0 && bound\noun = Binding\nouns\call && bound\kind = Binding\denotes\method |
| kernel/l1_emit_expr.lm2:1235 | Binding / binding log | # whether the cell of a TYPE argument is a TYPE in binding's log (section 7s): the class is read by the wo... |
| kernel/l1_emit_expr.lm2:1242 | Binding / binding log | # with no binding log an argument whose name starts with @ is a pointer TYPE (the same reading... |
| kernel/l1_emit_expr.lm2:1253 | Binding / binding log | bound :@BindingResult Binding\walk_slot_to_ref_result\result(calls, slot) |
| kernel/l1_emit_expr.lm2:1254 | Binding / binding log | if: bound != 0 && bound\kind = Binding\denotes\type |
| kernel/l1_emit_expr.lm2:1299 | Binding / binding log | # @ TYPE with no binding log to read its class (refused with its rule). The class comes from binding, not ... |
| kernel/l1_emit_expr.lm2:1312 | Binding / binding log | # with no binding log an argument that starts with @ is a pointer TYPE, of the size and alignm... |
| kernel/l1_emit_expr.lm2:1316 | Binding / binding log | bound :@BindingResult Binding\walk_slot_to_ref_result\result(calls, child_slot) |
| kernel/l1_emit_expr.lm2:1317 | Binding / binding log | if: bound != 0 && bound\kind = Binding\denotes\type |
| kernel/l1_emit_expr.lm2:1396 | Binding / binding log | bound :@BindingResult Binding\walk_slot_to_ref_result\result(calls, cell) |
| kernel/l1_emit_expr.lm2:1397 | Binding / binding log | if: bound != 0 && bound\noun = Binding\nouns\call && bound\kind = Binding\denotes\method |
| kernel/l1_emit_expr.lm2:1452 | Binding / binding log | bound :@BindingResult Binding\walk_slot_to_ref_result\result(calls, end_cell) |
| kernel/l1_emit_expr.lm2:1453 | Binding / binding log | if: bound != 0 && bound\noun = Binding\nouns\name && bound\kind = Binding\denotes\structure |
| kernel/l1_emit_expr.lm2:1491 | Binding / binding log | bound :@BindingResult Binding\walk_slot_to_ref_result\result(calls, end_cell) |
| kernel/l1_emit_expr.lm2:1492 | Binding / binding log | if: bound != 0 && bound\noun = Binding\nouns\name && bound\kind = Binding\denotes\structure |
| kernel/l1_emit_expr.lm2:1498 | Binding / binding log | bound :@BindingResult Binding\walk_slot_to_ref_result\result(calls, last) |
| kernel/l1_emit_fn.lm2:28 | Binding / binding log | calls :@BindingWalk 0 |
| kernel/l1_emit_fn.lm2:35 | Binding / binding log | work :@BindingWork 0 |
| kernel/l1_emit_stmt.lm2:29 | Binding / binding log | calls :@BindingWalk 0 |
| kernel/l1_emit_stmt.lm2:391 | Binding / binding log | # whether binding's log classes the cell as a declaration (section 7s): a head that names a TYPE of the re... |
| kernel/l1_emit_stmt.lm2:399 | Binding / binding log | bound :@BindingResult Binding\walk_slot_to_ref_result\result(calls, cell) |
| kernel/l1_emit_stmt.lm2:400 | Binding / binding log | if: bound != 0 && bound\noun = Binding\nouns\declaration |
| kernel/l1_emit_stmt.lm2:538 | Binding / binding log | bound :@BindingResult Binding\walk_slot_to_ref_result\result(calls, cell) |
| kernel/l1_emit_stmt.lm2:539 | Binding / binding log | if: bound != 0 && bound\noun = Binding\nouns\call && bound\kind = Binding\denotes\method |
| kernel/l1_emit_stmt.lm2:640 | Binding / binding log | collision :int BindingControl\walk_code_list_slot_name_live_to_int\visible(calls list source slot ... |
| kernel/l1_state.lm2:222 | Binding / binding log | # Binding\arena_target\formals). The list of the methods is cell 5 of the job: nodes of three cells (path,... |
| kernel/l1_unit.lm2:16 | Binding / binding log | calls :@BindingWalk 0 |
| kernel/l1_unit.lm2:20 | Binding / binding log | work :@BindingWork 0 |
| kernel/l1_unit.lm2:68 | Binding / binding log | work :@BindingWork |
| kernel/l1_unit.lm2:84 | Binding / binding log | if: L1EmitDecl\code_child\check(arena member) != 0 && Binding\work_method\add(work (cast: ... |
| kernel/l1_callee.lm2:5 | L1Callee | L1Callee: |
| kernel/l1_emit_expr.lm2:1082 | L1Callee | callee :@char L1Callee\text(arena := arena, unit_body := callee_root, result := bound, ref... |
| kernel/l1_emit_expr.lm2:1501 | L1Callee | callee :@char L1Callee\reference(arena := arena, unit_body := callee_root, result := bound, refuse... |
| kernel/atomic_doors.lm2:1 | atomic (case-insensitive) | # The atomic operations as ordinary C doors (UNIT-DECLARATIONS 6.1; L2_L3_CODING_INSTRUCTION:302): the three |
| kernel/atomic_doors.lm2:4 | atomic (case-insensitive) | # bootstrap requires one top-level package Structure per input and Memory is already one. libatomic declares |
| kernel/atomic_doors.lm2:8 | atomic (case-insensitive) | __atomic_load: |
| kernel/atomic_doors.lm2:13 | atomic (case-insensitive) | __atomic_store: |
| kernel/atomic_doors.lm2:18 | atomic (case-insensitive) | __atomic_exchange: |
| kernel/executor.lm2:303 | atomic (case-insensitive) | # keep changes the capacity row of the stub's Array and no membership; it is atomic, so a refu... |
| kernel/l1_unit.lm2:51 | atomic (case-insensitive) | # the atomic doors stand as records in the unit (the prototype: group of kernel/atomic_doors.lm2); no ... |
| kernel/memory.lm2:6 | atomic (case-insensitive) | # Memory and atomic access for the rest of the kernel. The C door stands only in these bodies: the same method... |
| kernel/memory.lm2:8 | atomic (case-insensitive) | # where it reads or writes no byte (7.24.1); a count of 0 therefore does nothing, whatever the pointers are. T... |
| kernel/memory.lm2:9 | atomic (case-insensitive) | # operations are ordinary C doors: their prototypes stand in kernel/atomic_doors.lm2, and the memory orders ar... |
| kernel/memory.lm2:117 | atomic (case-insensitive) | c.__atomic_load(sizeof(int) flag @loaded orders\relaxed) |
| kernel/memory.lm2:121 | atomic (case-insensitive) | c.__atomic_load(sizeof(int) flag @loaded orders\acquire) |
| kernel/memory.lm2:128 | atomic (case-insensitive) | c.__atomic_store(sizeof(int) flag @value orders\relaxed) |
| kernel/memory.lm2:130 | atomic (case-insensitive) | c.__atomic_store(sizeof(int) flag @value orders\release) |
| kernel/memory.lm2:138 | atomic (case-insensitive) | c.__atomic_exchange(sizeof(int) flag @value @previous orders\acquire) |
| kernel/memory.lm2:146 | atomic (case-insensitive) | c.__atomic_load(sizeof(size_t) counter @loaded orders\relaxed) |
| kernel/memory.lm2:153 | atomic (case-insensitive) | c.__atomic_store(sizeof(size_t) counter @value orders\relaxed) |
| kernel/memory.lm2:160 | atomic (case-insensitive) | c.__atomic_load(sizeof(@) (cast: (@@) cell) @loaded orders\relaxed) |
| kernel/memory.lm2:164 | atomic (case-insensitive) | c.__atomic_load(sizeof(@) (cast: (@@) cell) @loaded orders\acquire) |
| kernel/memory.lm2:170 | atomic (case-insensitive) | c.__atomic_store(sizeof(@) (cast: (@@) cell) @value orders\release) |
| kernel/unit.lm2:105 | atomic (case-insensitive) | # `layout`, `tls` and `prototype` by name (the modules layout.lm2, thread_tls.lm2 and atomic_d... |
| kernel/unit_declarations.lm2:136 | atomic (case-insensitive) | # places) as it was written; a registry of prototypes (the C doors, kernel/atomic_doors.lm2) as it was... |

## Table 2. Who needs the Python bootstrap today

Scope: tracked scripts and service files outside `lmx-dev/old/` that name `lmx-dev/bootstrap`, `bootstrap.py`, `check_kernel_draft` or `import bootstrap`. Not counted: the 247 tracked files of `lmx-dev/bootstrap/` itself, `*.md` and `*.html` docs, `dev/archive/` patches, and JSON receipts. Phase names are those of `tools/lmx_dev/new_sources.py` PHASES (lines 32-36): syntax, static, translate. No row serves the mirrors-and-manifests check by name; `new_sources.py` 348-350 and 565-567 hash the producer files into the cache and manifest key.

| File | Line(s) | What it calls or touches | Serves |
|---|---|---|---|
| tools/lmx_dev/bootstrap_worker.py | 30-31 | sys.path insert of lmx-dev/bootstrap; in-process `import bootstrap` and `from syntax import ...` | the worker of the source runs (the request's phase); started as a subprocess by new_sources.py 388 and 611 |
| tools/lmx_dev/graph_worker.py | 12, 42, 159 | `from bootstrap_worker import unsupported_message` (12); `from bootstrap import read_source_files` (42); sys.path insert (159) | graph export (catalogue `export_graph`); started by graph_tools.py 173 |
| tools/lmx_dev/graph_tools.py | 156, 176 | glob of lmx-dev/bootstrap/*.py into the watch list (no call) | graph service: watch list; launches graph_worker.py at 173 |
| tools/lmx_dev/native_syntax.py | 91-95 | translator_hash(): sha256 of lmx-dev/bootstrap/*.py, recorded as bootstrapProducerSha256 | the pin of the native syntax checker (check:syntax) |
| tools/lmx_dev/new_sources.py | 283-285, 326-328, 348-350, 388, 523, 541-543, 565-567, 611 | producer path and presence (283, 326, 541); producer hashes (348, 565); subprocess bootstrap_worker.py (388, 611); batch docstring (523) | the source-run route, phases syntax, static, translate |
| tools/lmx_dev/server_state.py | 94, 101, 117-118 | sha256 snapshot of lmx-dev/bootstrap, compared at start (no call) | server state: bootstrap change at restart |
| tools/lmx_dev/source_catalogue.py | 51 | digest of lmx-dev/bootstrap/*.py (no call) | catalogue producer digest |
| tools/lmx_dev/tests/test_bootstrap_worker_catalogue_write.py | 13, 15 | sys.path insert; `import bootstrap_worker` | test of bootstrap_worker |
| tools/lmx_dev/tests/test_catalogue_export_streaming.py | 22, 24 | writes a fake bootstrap.py (no call) | fixture |
| tools/lmx_dev/tests/test_catalogue_phase_retention.py | 31, 120 | copytree of lmx-dev/bootstrap (31); producer path syntax.py (120) | fixture |
| tools/lmx_dev/tests/test_catalogue_stale_scope.py | 22, 51, 53, 55 | creates lmx-dev/bootstrap fixtures (no call) | fixture |
| tools/lmx_dev/tests/test_doc_examples.py | 123 | writes a fixture translator.py (no call) | fixture |
| tools/lmx_dev/tests/test_graph_tools.py | 32, 87 | copytree (32); edits syntax.py (87) | fixture |
| tools/lmx_dev/tests/test_kernel_tree_check_file.py | 27, 29 | writes a fixture bootstrap.py (no call) | fixture |
| tools/lmx_dev/tests/test_native_syntax.py | 43 | writes a fixture translator.py (no call) | fixture |
| tools/lmx_dev/tests/test_new_sources.py | 28 | copytree of lmx-dev/bootstrap | fixture |
| tools/lmx_dev/tests/test_server_state.py | 49, 50, 73 | writes a fixture bootstrap.py (no call) | fixture |
| tools/lmx_dev/tests/test_slots.py | 416, 418 | sys.path insert (416); `import check_kernel_draft as driver` (418) | test of the check driver |
| tools/lmx_dev/tests/test_worker.py | 33, 34 | writes a fixture bootstrap.py (no call) | fixture |
| tools/*.sh | - | no reference: bootstrap_l1.sh, build_from_seed.sh and run_self_build.sh match only their own names and comments | none |
| lmx-dev/kernel-3/*.json | - | no reference: bootstrap-check.json has a format name; module-ledger.json has a key name | none |
| .github/workflows/c99-macos.yml | 18 | `python3 -B lmx-dev/bootstrap/check_kernel_draft.py --case lower_case` | CI job (macOS C99), case lower_case |
| dev/acceptance_speed/haiku/measure_step5.py | 30-31 | sys.path insert; `import check_kernel_draft as checker` | acceptance speed measure, step 5 |
| dev/acceptance_speed/haiku/test_measure_step5.py | 15 | `import check_kernel_draft as checker` | test of the measure script |
| dev/k3-actors/coder/first-native/first_native.py | 91-95 | runs lmx-dev/bootstrap/bootstrap.py on kernel/ and tests/tool_entry.lm2 | native probe, translate |
| dev/k3-actors/coder/probes/bootstrap_parse.py | 8-9 | sys.path insert; `from syntax import parse_source` | syntax probe (parse only) |
| dev/k3-frames/fable/flow_census.py | 27, 32 | sys.path insert; `from bootstrap import input_files` | flow census probe |
| dev/k3-frames/terra/call_stack_diagnostics.py | 13-14, 44 | BOOTSTRAP path; runs bootstrap.py for each case by subprocess (44) | call-stack diagnostics, translate |
| dev/k3-frames/terra/merge_sibling_reports.py | 77 | help text only | none |
| dev/k3-frames/terra/scale_probe.py | 83, 90-91 | `git archive <commit> lmx-dev/bootstrap` (83); runs translator bootstrap.py (90-91) | scale probe, translate |
| dev/k3-message/haiku/archive-20261218/wsl_run_00e0e9935.sh | 39, 42, 47 | lists CASES of check_kernel_draft.py (39, 42); runs it on lmx-dev/kernel-3 (47) | archived WSL run |
| dev/k3-message/haiku/reach_measure.py | 19, 22 | sys.path insert; `from check_kernel_draft import CASES, draft_modules` | reach measure of the cases |
| dev/k3-message/haiku/wsl_run_tcc.sh | 43, 47, 54 | lists CASES (43); validates names (47); runs check_kernel_draft.py on lmx-dev/kernel-3 (54) | WSL TinyCC run, all cases in one process |
| dev/k3-message/haiku/wsl_translate_entries.py | 6 | docstring only | none |
| dev/k3-r8-child/haiku/run_hang_probe.sh | 16 | runs bootstrap.py on kernel/ and tests/executor.lm2 | hang probe, translate |
| dev/k3-r8-child/haiku/run_overdue_child_probe.sh | 10 | runs bootstrap.py on overdue_child_probe.lm2 | overdue-child probe, translate |
| dev/k3-r8-child/haiku/run_overdue_probe.sh | 10 | runs bootstrap.py on overdue_probe.lm2 | overdue probe, translate |
| dev/leaf_writer/opus/l1/check_dedent.py | 9 | comment only | none |
| dev/plan-lead/helper/scripts/probe-b5.sh | 13 | runs check_kernel_draft.py (fast profile, TinyCC, lp64) | probe b5 check run |
| dev/plan-lead/helper/scripts/verify-short.sh | 13 | runs check_kernel_draft.py for cases binding, binding_draft, expression_draft, lower | short verify run on WSL |
| dev/wsl_acceptance/opus/test_wsl_acceptance.py | 10-11 | sys.path insert; `from check_kernel_draft import CASES, selected_case_names` | test of the acceptance driver |
| dev/wsl_acceptance/opus/wsl_acceptance.py | 74-76 | execs check_kernel_draft.py with --config and --timeout 900 | ACCEPTANCE DRIVER (WSL) |
| dev/wsl_acceptance/opus/wsl_draft_acceptance.sh | 50, 52 | runs wsl_acceptance.py (50); line 52 only echoes "check_kernel_draft rc" | acceptance wrapper (WSL) |
| dev/wsl_acceptance/opus/wsl_lock_check.sh | 28 | pgrep for check_kernel_draft.py processes (starts nothing) | lock check |
| dev/wsl_acceptance/terra/sample_memory.py | 103-105 | names bootstrap.py, bootstrap_worker.py and check_kernel_draft.py as process classes (starts nothing) | memory sampler of the acceptance run |
| dev/wsl_acceptance/terra/test_sample_memory.py | 46, 72, 105 | fake process argv naming check_kernel_draft.py | test of sample_memory |
| lmx-dev/redesign/astra/check_restored_sources.py | 22 | lists lmx-dev/bootstrap among directories it checks | restoration check |
| lmx-dev/redesign/astra/check_restored_tools.py | 25-27, 79 | lists three bootstrap test files (25-27); names lmx-dev/bootstrap/tests/test_repair_20261214.py as a command of its check list (79) | restoration check, test run |
| lmx-dev/redesign/astra/kernel-draft/bootstrap_astra.py | 12 | `import bootstrap` | astra kernel-draft copy |
| lmx-dev/redesign/astra/migrate_bootstrap_sources.py | 42 | path mapping (no call) | source migration |
| lmx-dev/redesign/astra/migrate_restored_sources.py | 82 | target-prefix test (no call) | source migration |
| lmx-dev/redesign/haiku/first-item/probes/abi_extent.py | 3, 13 | sys.path insert | first-item probe (ABI extent) |
| lmx-dev/redesign/haiku/first-item/probes/astra_callback_c.py | 4, 143 | sys.path insert; fixture native_callback_sync.lm2 | first-item probe (callback C) |
| lmx-dev/redesign/haiku/first-item/probes/astra_probe_abi.py | 4, 141 | sys.path insert; same fixture | first-item probe (ABI) |
| lmx-dev/redesign/haiku/first-item/probes/astra_probe_llp64.py | 4, 141 | sys.path insert; same fixture | first-item probe (LLP64) |
| lmx-dev/redesign/haiku/first-item/probes/astra_probe_target.py | 3, 10, 148 | sys.path insert; same fixture | first-item probe (target) |
| lmx-dev/redesign/haiku/first-item/probes/callback_in_wrapper.py | 4 | sys.path insert | first-item probe (callback wrapper) |
| lmx-dev/redesign/haiku/first-item/probes/counters.sh | 4, 14 | `git archive <commit> lmx-dev/bootstrap` into a temporary folder | per-commit export for probes |
| lmx-dev/redesign/haiku/first-item/probes/emit_abi.py | 12 | sys.path insert | first-item probe (emit) |
| lmx-dev/redesign/haiku/first-item/probes/fixture_translate.py | 3 | sys.path insert | first-item probe (fixture) |
| lmx-dev/redesign/haiku/first-item/probes/typing_raw_pointer.py | 4 | sys.path insert | first-item probe (typing) |
| lmx-dev/redesign/haiku/nesting/apply_nesting.py | 21 | sys.path insert (LMX_REPO) | nesting tool |
| lmx-dev/redesign/haiku/old-p0-check/old_p0_check.py | 12, 30, 275 | git archive of lmx-dev/bootstrap (275); docstring names syntax.py for the syntax phase (30) | old P0 check, syntax |
| lmx-dev/redesign/haiku/old-p0-check/old_p0_closers.py | 252, 270, 310 | builds the argv of a bootstrap.py run over the request's sources (252); git archive (270, 310) | old P0 closers check, translate |
| lmx-dev/redesign/haiku/stage-0/closure_inventory.py | 6-9, 498-512 | names bootstrap files in its scope list (6-9); report text (498-512) | inventory report |
| lmx-dev/redesign/sonnet/c-door/apply_closers.py | 18 | sys.path insert | c-door tool |
| lmx-dev/redesign/sonnet/c-door/cnames.py | 23 | sys.path insert | c-door tool |
| lmx-dev/redesign/sonnet/c-door/separators.py | 19 | sys.path insert | c-door tool |
| lmx-dev/redesign/sonnet/c-door/wrappers.py | 17 | sys.path insert | c-door tool |
| lmx-dev/redesign/sonnet/expression/compare/compare_seed.py | 9 | usage line `python lmx-dev/bootstrap/bootstrap.py ...` | expression compare, usage |
| lmx-dev/redesign/sonnet/handoff-20261210/tools/affected_wt.sh | 4, 8 | usage (4); execs check_kernel_draft.py (8) | affected-worktree check |
| lmx-dev/redesign/sonnet/handoff-20261210/tools/cases.py | 1 | docstring only | none |
| lmx-dev/redesign/sonnet/lowering/run_probes.py | 21 | sys.path insert | lowering probes |
| lmx-dev/redesign/sonnet/lowering/verify_signature_mutation.py | 310 | builds the argv of a bootstrap.py translate run (-E -s -B) (310) | signature-mutation check, translate |
| lmx-dev/redesign/sonnet/rename/check_equiv.py | 19 | sys.path insert | rename equivalence check |
| lmx-dev/redesign/sonnet/rename/collisions.py | 9 | sys.path insert | rename collisions |
| lmx-dev/redesign/sonnet/rename/rename_groups.py | 32 | default path DEFAULT_BOOT (no call) | rename tool |
| lmx-dev/review/fable-20261207/emit.py | 12 | sys.path insert | emit tool |
| lmx-dev/review/fable/tools/census_removed_forms.py | 18 | list of directories to scan (no call) | census of removed forms |

## Table 3. What only the tests of the shells run

Shells (a): `kernel/service.lm2`, `parser_service.lm2`, `translation_service.lm2`, `translation_worker.lm2`, `translation_packet.lm2`, `translation_map.lm2`, `translation_result.lm2`, `translation.lm2`. Set (b): the 46 `tests/*.lm2` files that name one of their groups (Service, ParserService, TranslationService, TranslationWorker, TranslationPacket, TranslationMap, TranslationResult or Translation).

Methods: calls written with a parenthesis into one of the 19 components that stay (thread, thread_mail, post, deliver, executor, executor_mail, child, settle, reparent, orphan, turn, schedule, collection, checkpoint, running_lane, running_work, callback, message, ownership), with the path as written at the call site. Constants written without a parenthesis, such as `Post\status\ok`, are not methods and are not listed. Caller column: `k:` = a line of a shell (kernel/), `t:` = a line of a set-(b) test (tests/); file:line. Last two columns: file (number of distinct call lines); NONE = no such file.

| Method (call path) | Callers in (a)+(b) | Tests outside (b) calling it by path | Other kernel files calling it |
|---|---|---|---|
| `Child\parent\drop_prepared()` | t:ownership.lm2:287; t:ownership.lm2:895; t:ownership.lm2:901 | NONE | turn.lm2(1), executor.lm2(1) |
| `Child\parent\droppable()` | t:ownership.lm2:895 | NONE | turn.lm2(1) |
| `Child\parent_arena\commit()` | t:ownership.lm2:281; t:ownership.lm2:982 | NONE | turn.lm2(1) |
| `Child\parent_arena\provide()` | t:ownership.lm2:279; t:ownership.lm2:977 | NONE | turn.lm2(1) |
| `Child\parent_arena\publish()` | t:ownership.lm2:886; t:ownership.lm2:968; t:ownership.lm2:984 | NONE | executor.lm2(1) |
| `Child\parent_arena\publishable()` | t:ownership.lm2:272; t:ownership.lm2:886; t:ownership.lm2:932; t:ownership.lm2:968 | NONE | turn.lm2(1) |
| `Child\parent_arena_child_arena_message\attach()` | t:ownership.lm2:1039; t:ownership.lm2:1048; t:ownership.lm2:1056 | NONE | NONE |
| `Child\parent_arena_child_arena_message\attachable()` | t:ownership.lm2:1039; t:ownership.lm2:1048; t:ownership.lm2:1050; t:ownership.lm2:1052 | NONE | settle.lm2(1) |
| `Child\parent_arena_child_arena_message\hand()` | t:ownership.lm2:1054 | NONE | settle.lm2(1) |
| `Child\parent_source_arena_child_arena_result_graph_eternal_roots_limit\reserve()` | t:executor.lm2:69; t:executor.lm2:99; t:executor.lm2:183; t:executor.lm2:192; t:executor.lm2:236; t:executor.lm2:237; t:executor.lm2:245; t:executor.lm2:272; t:executor.lm2:280; t:orphan_carry.lm2:22; t:orphan_carry.lm2:23; t:orphan_carry.lm2:31; t:ownership.lm2:270; t:ownership.lm2:271; t:ownership.lm2:874; t:ownership.lm2:875; t:ownership.lm2:918; t:ownership.lm2:958; t:ownership.lm2:959 | orphan_print_after_adopt.lm2(3) | executor.lm2(1) |
| `Child\source_arena_child_arena_graph_eternal_roots_limit\create()` | t:ownership.lm2:381 | child.lm2(1) | NONE |
| `Collection\arena_thread\collect()` | t:executor_mail.lm2:184; t:ownership.lm2:497 | memory.lm2(14), array_snapshot.lm2(1), physical.lm2(1), collect_current.lm2(1), callback.lm2(3), array_commit.lm2(1), name_identity.lm2(2) | turn.lm2(1) |
| `Deliver\arena_destination_payload\create()` | k:parser_service.lm2:87; k:parser_service.lm2:173; k:translation_packet.lm2:125; k:translation_service.lm2:210; t:mail.lm2:417; t:mail.lm2:432; t:translation_service.lm2:77; t:translation_service_mail.lm2:22; t:translation_service_start.lm2:111 | NONE | NONE |
| `Deliver\arena_limit\create()` | t:mail.lm2:383 | NONE | NONE |
| `Deliver\arena_postman_letter_destination_donor\send()` | k:parser_service.lm2:88; k:translation_service.lm2:211 | NONE | NONE |
| `Deliver\arena_postman_registry\create()` | t:mail.lm2:395; t:mail.lm2:403; t:mail.lm2:435 | NONE | NONE |
| `Deliver\letter\read()` | k:parser_service.lm2:75; k:parser_service.lm2:215; k:translation_service.lm2:194 | NONE | deliver.lm2(2) |
| `Deliver\postman_destination_to_int\step()` | t:mail.lm2:405 | NONE | NONE |
| `Deliver\postman_destination_to_ref_lmx\child()` | t:mail.lm2:410; t:mail.lm2:412 | NONE | NONE |
| `Deliver\record_to_ref_lmx\thread()` | k:parser_service.lm2:223; k:translation_service.lm2:59; k:translation_service.lm2:60; k:translation_service.lm2:267; k:translation_service.lm2:276 | NONE | deliver.lm2(1) |
| `Deliver\service_address\find()` | t:mail.lm2:456 | NONE | NONE |
| `Deliver\service_letter_donor\post()` | t:mail.lm2:418; t:mail.lm2:433; t:mail.lm2:450 | NONE | NONE |
| `Deliver\service_to_int\turn()` | t:mail.lm2:433; t:mail.lm2:436; t:mail.lm2:452 | NONE | NONE |
| `Deliver\service_to_ref_DeliverServiceFields\fields()` | t:mail.lm2:396 | NONE | NONE |
| `ExecutorMail\arena_code_output_output_count_error_error_count\create()` | t:executor_mail.lm2:47 | NONE | NONE |
| `ExecutorMail\arena_sender_payload\create()` | t:executor_mail.lm2:48; t:executor_mail.lm2:89 | NONE | NONE |
| `ExecutorMail\item_argc_argv\post()` | t:executor_mail.lm2:83; t:executor_mail.lm2:99 | NONE | NONE |
| `ExecutorMail\item_code_output_output_count_error_error_count\send()` | t:executor_mail.lm2:103; t:executor_mail.lm2:110; t:executor_mail.lm2:118 | NONE | NONE |
| `ExecutorMail\item_out_err_code\take()` | t:executor_mail.lm2:145; t:executor_mail.lm2:164; t:executor_mail.lm2:167; t:executor_mail.lm2:174 | NONE | NONE |
| `Executor\chunk_size_turn_limit_close_limit\open()` | t:executor.lm2:33; t:executor.lm2:168; t:executor.lm2:218; t:executor.lm2:311; t:executor.lm2:335; t:executor.lm2:356; t:executor.lm2:378; t:executor.lm2:412; t:executor_mail.lm2:59; t:orphan_carry.lm2:4; t:parser_service.lm2:14; t:translation_service_start.lm2:11 | orphan_print_after_adopt.lm2(1) | NONE |
| `Executor\item_entry\run()` | t:executor.lm2:340; t:executor.lm2:364; t:executor.lm2:385; t:parser_service.lm2:25; t:translation_service_start.lm2:16 | NONE | NONE |
| `Executor\item_entry_ticks_now\step()` | t:executor.lm2:118; t:executor.lm2:124; t:executor.lm2:199; t:executor.lm2:203; t:executor.lm2:393; t:executor.lm2:395; t:executor_mail.lm2:125 | NONE | NONE |
| `Executor\item_now\renew()` | t:executor.lm2:385; t:executor.lm2:388; t:executor.lm2:390 | NONE | NONE |
| `Executor\item_to_int\close()` | t:executor.lm2:136; t:executor.lm2:145; t:executor.lm2:150; t:executor.lm2:154; t:executor.lm2:206; t:executor.lm2:210; t:executor.lm2:300; t:executor.lm2:304; t:executor.lm2:323; t:executor.lm2:327; t:executor.lm2:345; t:executor.lm2:349; t:executor.lm2:367; t:executor.lm2:371; t:executor.lm2:398; t:executor.lm2:402; t:executor.lm2:423; t:executor.lm2:453; t:executor.lm2:457; t:executor.lm2:474; t:executor_mail.lm2:187; t:executor_mail.lm2:191; t:orphan_carry.lm2:54; t:orphan_carry.lm2:58; t:parser_service.lm2:28; t:parser_service.lm2:32; t:translation_service_start.lm2:17; t:translation_service_start.lm2:21 | orphan_print_after_adopt.lm2(2) | executor.lm2(1) |
| `Executor\item_to_ref_ExecutorFields\fields()` | t:executor.lm2:36; t:executor.lm2:171; t:executor.lm2:221; t:executor.lm2:314; t:executor.lm2:338; t:executor.lm2:359; t:executor.lm2:381; t:executor.lm2:415; t:executor_mail.lm2:62; t:orphan_carry.lm2:7; t:parser_service.lm2:17 | orphan_print_after_adopt.lm2(1) | executor_mail.lm2(3) |
| `Message\arena_graph\plain()` | t:mail.lm2:78; t:ownership.lm2:94; t:ownership.lm2:612; t:ownership.lm2:1031; t:ownership.lm2:1032; t:ownership.lm2:1033; t:thread.lm2:109 | name_identity.lm2(1), child.lm2(1), running_message.lm2(1), memory.lm2(8) | collection.lm2(1), post.lm2(1), reparent.lm2(2), graph_transfer.lm2(1), retention.lm2(1), executor_mail.lm2(1), deliver.lm2(1) |
| `Message\canonical_chunk_size\open()` | k:parser_service.lm2:32; k:parser_service.lm2:82; k:parser_service.lm2:161; k:translation_packet.lm2:46; k:translation_service.lm2:123; k:translation_service.lm2:203; t:definition_collision_check.lm2:11; t:definition_unreached_check.lm2:10; t:executor.lm2:68; t:executor.lm2:98; t:executor.lm2:180; t:executor.lm2:188; t:executor.lm2:231; t:executor.lm2:232; t:executor.lm2:242; t:executor.lm2:271; t:executor.lm2:277; t:executor_mail.lm2:43; t:flat_driver.lm2:15; t:flat_unit_probe.lm2:14; t:forms.lm2:14; t:l1_binding_jump.lm2:12; t:l1_callee.lm2:15; t:l1_control_flow.lm2:13; t:l1_emit_decl.lm2:14; t:l1_emit_expr.lm2:14; t:l1_emit_fn.lm2:16; t:l1_emit_header.lm2:28; t:l1_emit_stmt.lm2:15; t:l1_graph.lm2:13; t:l1_receivers.lm2:12; t:l1_state.lm2:13; t:l1_text.lm2:13; t:l1_two_routes.lm2:24; t:l1_unit.lm2:14; t:lower.lm2:16; t:lower.lm2:32; t:lower_case.lm2:17; t:lower_control_roundtrip.lm2:14; t:lower_draft.lm2:14; t:lower_run.lm2:14; t:mail.lm2:32; t:mail.lm2:67; t:mail.lm2:380; t:mail.lm2:414; t:mail.lm2:429; t:orphan_carry.lm2:17; t:orphan_carry.lm2:18; t:orphan_carry.lm2:28; t:ownership.lm2:90; t:ownership.lm2:104; t:ownership.lm2:265; t:ownership.lm2:266; t:ownership.lm2:378; t:ownership.lm2:396; t:ownership.lm2:607; t:ownership.lm2:642; t:ownership.lm2:869; t:ownership.lm2:870; t:ownership.lm2:915; t:ownership.lm2:953; t:ownership.lm2:954; t:ownership.lm2:1022; t:ownership.lm2:1023; t:ownership.lm2:1024; t:parser_random.lm2:21; t:parser_set.lm2:102; t:printer.lm2:17; t:recipe.lm2:13; t:thread.lm2:62; t:thread.lm2:106; t:thread.lm2:251; t:translation_map.lm2:10; t:translation_service.lm2:11; t:translation_service.lm2:12; t:translation_service.lm2:13; t:translation_service_mail.lm2:87; t:translation_service_start.lm2:70; t:translation_worker.lm2:49 | child.lm2(4), r0-program.txt(1), callback.lm2(7), lower-array-actual.txt(1), running.lm2(10), name_identity.lm2(1), tool_entry.lm2(1), running_message.lm2(1), parser_parallel.lm2(2), thread_leave.lm2(3), memory.lm2(15), array_snapshot_oom.lm2(2), orphan_print_after_adopt.lm2(3), array_snapshot_reason.lm2(2), l1_unit_file.lm2(1), collect_current.lm2(2) | child.lm2(1), reparent.lm2(2), graph_transfer.lm2(1), retention.lm2(1), executor_mail.lm2(2), post.lm2(1), collection.lm2(1), executor.lm2(2), stub.lm2(1) |
| `Message\chunk_size\open()` | t:definition_collision_check.lm2:8; t:definition_unreached_check.lm2:7; t:flat_driver.lm2:12; t:flat_unit_probe.lm2:11; t:forms.lm2:11; t:l1_binding_jump.lm2:9; t:l1_callee.lm2:12; t:l1_control_flow.lm2:9; t:l1_emit_decl.lm2:11; t:l1_emit_expr.lm2:11; t:l1_emit_fn.lm2:13; t:l1_emit_header.lm2:25; t:l1_emit_stmt.lm2:12; t:l1_graph.lm2:10; t:l1_receivers.lm2:9; t:l1_state.lm2:10; t:l1_text.lm2:10; t:l1_two_routes.lm2:21; t:l1_unit.lm2:11; t:lower.lm2:13; t:lower.lm2:29; t:lower_case.lm2:14; t:lower_control_roundtrip.lm2:11; t:lower_draft.lm2:11; t:lower_run.lm2:11; t:mail.lm2:7; t:ownership.lm2:1065; t:parser_random.lm2:18; t:parser_set.lm2:101; t:printer.lm2:14; t:recipe.lm2:10; t:thread.lm2:43; t:translation_map.lm2:7; t:translation_packet_owner.lm2:8; t:translation_packet_smoke.lm2:8; t:translation_result.lm2:7; t:translation_result_invalid.lm2:7 | callback.lm2(3), array_snapshot_reason.lm2(1), tool_entry.lm2(1), child.lm2(2), binding_find_compat.lm2(1), running.lm2(4), running_message.lm2(1), actual_attempt.lm2(1), array_snapshot.lm2(2), lower-array-actual.txt(1), parser_parallel.lm2(2), thread_leave.lm2(1), platform_file.lm2(1), collect_current.lm2(1), name_identity.lm2(1), r0-program.txt(1), array_commit.lm2(1), l1_unit_file.lm2(1), array_snapshot_oom.lm2(1), memory.lm2(1), binding_find_fault.lm2(1), binding_name_fault.lm2(1) | stub.lm2(1), executor.lm2(1) |
| `Message\item_to_int\is_message()` | t:ownership.lm2:770; t:ownership.lm2:825 | NONE | executor_mail.lm2(1), post.lm2(2) |
| `Message\item_to_int\is_thread()` | k:service.lm2:183; k:service.lm2:280; t:ownership.lm2:631; t:thread.lm2:110 | NONE | collection.lm2(1), schedule.lm2(1), reparent.lm2(3), post.lm2(1), manager.lm2(2), thread.lm2(1), deliver.lm2(3) |
| `Message\item_to_ref_MessageFields\fields()` | k:parser_service.lm2:78; k:parser_service.lm2:217; k:translation_service.lm2:197; k:translation_service.lm2:260; t:executor_mail.lm2:17; t:executor_mail.lm2:104; t:executor_mail.lm2:111; t:executor_mail.lm2:119; t:executor_mail.lm2:136; t:mail.lm2:109; t:mail.lm2:234; t:mail.lm2:235; t:mail.lm2:392; t:mail.lm2:420; t:mail.lm2:438; t:mail.lm2:445; t:ownership.lm2:14; t:ownership.lm2:382; t:ownership.lm2:630; t:ownership.lm2:670; t:ownership.lm2:1037; t:ownership.lm2:1038; t:thread.lm2:112 | memory.lm2(2), running_message.lm2(1) | reparent.lm2(1), settle.lm2(1), executor_mail.lm2(2), orphan.lm2(1), deliver.lm2(1), child.lm2(1), thread_mail.lm2(3), post.lm2(1) |
| `Orphan\arena_owner\create()` | t:executor.lm2:248; t:orphan_carry.lm2:42; t:ownership.lm2:231; t:ownership.lm2:701 | orphan_print_after_adopt.lm2(1) | NONE |
| `Orphan\ledger_child_now_limit\adopt()` | t:executor.lm2:249; t:executor.lm2:283; t:orphan_carry.lm2:45; t:ownership.lm2:240; t:ownership.lm2:702; t:ownership.lm2:746; t:ownership.lm2:756 | orphan_print_after_adopt.lm2(1) | NONE |
| `Orphan\ledger_now\maintain()` | t:ownership.lm2:715; t:ownership.lm2:725; t:ownership.lm2:729 | NONE | NONE |
| `Orphan\ledger_to_size_t\count()` | t:executor.lm2:265; t:executor.lm2:297; t:ownership.lm2:244; t:ownership.lm2:247; t:ownership.lm2:708; t:ownership.lm2:717; t:ownership.lm2:725; t:ownership.lm2:729; t:ownership.lm2:746; t:ownership.lm2:758 | NONE | NONE |
| `Orphan\ledger_to_size_t\reclaimed()` | t:ownership.lm2:708; t:ownership.lm2:717; t:ownership.lm2:725; t:ownership.lm2:729; t:ownership.lm2:768 | NONE | NONE |
| `Orphan\owner\release()` | t:ownership.lm2:758 | NONE | settle.lm2(2) |
| `Ownership\arena\releasable()` | t:translation_map.lm2:134; t:translation_map.lm2:138; t:translation_map.lm2:148; t:translation_map.lm2:157; t:translation_map.lm2:169; t:translation_map.lm2:187; t:translation_map.lm2:204; t:translation_packet_owner.lm2:107 | callback.lm2(1), actual_attempt.lm2(1), array_snapshot.lm2(2) | executor.lm2(1), post.lm2(2), settle.lm2(1), orphan.lm2(1), child.lm2(1) |
| `Ownership\arena\release()` | k:parser_service.lm2:39; k:parser_service.lm2:43; k:parser_service.lm2:89; k:parser_service.lm2:175; k:service.lm2:301; k:translation_map.lm2:58; k:translation_packet.lm2:15; k:translation_service.lm2:168; k:translation_service.lm2:212; k:translation_worker.lm2:26; t:definition_collision_check.lm2:13; t:definition_collision_check.lm2:17; t:definition_collision_check.lm2:18; t:definition_collision_check.lm2:22; t:definition_collision_check.lm2:23; t:definition_collision_check.lm2:29; t:definition_unreached_check.lm2:12; t:definition_unreached_check.lm2:16; t:definition_unreached_check.lm2:17; t:definition_unreached_check.lm2:21; t:definition_unreached_check.lm2:22; t:definition_unreached_check.lm2:28; t:executor_mail.lm2:50; t:executor_mail.lm2:53; t:flat_driver.lm2:26; t:flat_unit_probe.lm2:25; t:forms.lm2:25; t:l1_binding_jump.lm2:14; t:l1_binding_jump.lm2:18; t:l1_binding_jump.lm2:19; t:l1_binding_jump.lm2:23; t:l1_binding_jump.lm2:24; t:l1_binding_jump.lm2:29; t:l1_callee.lm2:26; t:l1_control_flow.lm2:15; t:l1_control_flow.lm2:19; t:l1_control_flow.lm2:20; t:l1_control_flow.lm2:24; t:l1_control_flow.lm2:25; t:l1_control_flow.lm2:30; t:l1_emit_decl.lm2:29; t:l1_emit_expr.lm2:25; t:l1_emit_fn.lm2:27; t:l1_emit_header.lm2:45; t:l1_emit_stmt.lm2:26; t:l1_graph.lm2:30; t:l1_receivers.lm2:23; t:l1_state.lm2:24; t:l1_text.lm2:24; t:l1_two_routes.lm2:35; t:l1_unit.lm2:25; t:lower.lm2:25; t:lower.lm2:43; t:lower_case.lm2:30; t:lower_control_roundtrip.lm2:16; t:lower_control_roundtrip.lm2:20; t:lower_control_roundtrip.lm2:21; t:lower_control_roundtrip.lm2:25; t:lower_control_roundtrip.lm2:26; t:lower_control_roundtrip.lm2:31; t:lower_draft.lm2:25; t:lower_run.lm2:25; t:mail.lm2:23; t:mail.lm2:39; t:mail.lm2:171; t:mail.lm2:222; t:mail.lm2:326; t:mail.lm2:370; t:mail.lm2:443; t:mail.lm2:462; t:ownership.lm2:95; t:ownership.lm2:109; t:ownership.lm2:122; t:ownership.lm2:390; t:ownership.lm2:405; t:ownership.lm2:446; t:ownership.lm2:635; t:ownership.lm2:1060; t:ownership.lm2:1102; t:parser_random.lm2:69; t:parser_set.lm2:134; t:printer.lm2:43; t:recipe.lm2:15; t:recipe.lm2:20; t:recipe.lm2:27; t:thread.lm2:49; t:thread.lm2:69; t:thread.lm2:84; t:thread.lm2:125; t:translation_map.lm2:12; t:translation_map.lm2:16; t:translation_map.lm2:17; t:translation_map.lm2:22; t:translation_packet_owner.lm2:12; t:translation_packet_smoke.lm2:12; t:translation_result.lm2:17; t:translation_result.lm2:27; t:translation_result_invalid.lm2:34; t:translation_service.lm2:16; t:translation_service.lm2:18; t:translation_service.lm2:20; t:translation_service.lm2:38; t:translation_service_mail.lm2:94; t:translation_service_mail.lm2:97; t:translation_service_start.lm2:78; t:translation_service_start.lm2:91; t:translation_service_start.lm2:109; t:translation_service_start.lm2:113; t:translation_worker.lm2:53 | array_snapshot_oom.lm2(6), array_commit.lm2(1), binding_name_fault.lm2(1), binding_find_fault.lm2(1), memory.lm2(7), collect_current.lm2(2), binding_find_compat.lm2(1), lower-array-actual.txt(1), running.lm2(4), platform_file.lm2(4), thread_leave.lm2(3), actual_attempt.lm2(1), name_identity.lm2(7), array_snapshot.lm2(2), array_snapshot_reason.lm2(6), tool_entry.lm2(1), l1_unit_file.lm2(1) | retention.lm2(2), executor_mail.lm2(5), executor.lm2(3), stub.lm2(9), child.lm2(2), reparent.lm2(2), graph_transfer.lm2(1), post.lm2(5) |
| `Ownership\destination_source_to_int\attach()` | t:mail.lm2:171; t:mail.lm2:443; t:ownership.lm2:401 | name_identity.lm2(5), memory.lm2(1) | post.lm2(2), reparent.lm2(1) |
| `Ownership\destination_source_to_int\preflight()` | t:ownership.lm2:1058 | callback.lm2(1) | child.lm2(1) |
| `Ownership\destination_source_to_int\splice()` | t:ownership.lm2:1058 | NONE | child.lm2(1) |
| `Post\arena_box_model_match_result\select_owned()` | k:translation_service.lm2:86; t:translation_service_mail.lm2:114; t:translation_service_mail.lm2:117; t:translation_service_mail.lm2:124; t:translation_service_mail.lm2:129 | NONE | NONE |
| `Post\arena_box_parent\inbox()` | t:executor_mail.lm2:132; t:mail.lm2:146 | NONE | collection.lm2(1) |
| `Post\arena_box_target\stage()` | t:mail.lm2:179; t:mail.lm2:185; t:mail.lm2:191 | NONE | thread_mail.lm2(1) |
| `Post\arena_box_target_donor\accept()` | k:service.lm2:320; t:mail.lm2:140; t:mail.lm2:206; t:mail.lm2:210; t:mail.lm2:240 | NONE | thread_mail.lm2(1) |
| `Post\arena_box_to_int\close()` | t:mail.lm2:216; t:mail.lm2:220 | running.lm2(1) | thread.lm2(3) |
| `Post\arena_box_to_ref_lmx\open()` | k:parser_service.lm2:189; t:mail.lm2:155 | NONE | deliver.lm2(1), thread_mail.lm2(1) |
| `Post\arena_box_to_ref_lmx\take_receive()` | t:mail.lm2:124; t:mail.lm2:162; t:mail.lm2:164; t:mail.lm2:454 | NONE | thread_mail.lm2(1) |
| `Post\arena_cursor\take()` | k:parser_service.lm2:198; t:mail.lm2:158 | NONE | thread_mail.lm2(1) |
| `Post\box_to_int\discard()` | t:mail.lm2:179 | NONE | turn.lm2(1) |
| `Post\box_to_int\publish()` | t:mail.lm2:177; t:mail.lm2:187 | NONE | turn.lm2(1) |
| `Post\box_to_ref_PostFields\fields()` | t:mail.lm2:115; t:mail.lm2:183; t:translation_service_mail.lm2:30; t:translation_service_mail.lm2:51 | NONE | NONE |
| `Post\box_to_ref_lmx\inbox()` | t:mail.lm2:113 | NONE | NONE |
| `Post\box_to_size_t\inbox()` | t:mail.lm2:113; t:mail.lm2:126; t:mail.lm2:128; t:mail.lm2:144; t:mail.lm2:164; t:mail.lm2:216; t:mail.lm2:220; t:mail.lm2:245; t:mail.lm2:249; t:mail.lm2:251; t:mail.lm2:423; t:mail.lm2:436; t:mail.lm2:452; t:translation_service_mail.lm2:130; t:translation_service_mail.lm2:135 | NONE | deliver.lm2(1) |
| `Post\box_to_size_t\outbox()` | t:mail.lm2:177; t:mail.lm2:181; t:mail.lm2:187; t:mail.lm2:191 | NONE | NONE |
| `Post\box_to_size_t\staged()` | t:mail.lm2:177; t:mail.lm2:181; t:mail.lm2:187 | NONE | NONE |
| `Post\cursor_to_int\close()` | k:parser_service.lm2:207; t:mail.lm2:160; t:mail.lm2:258 | NONE | thread_mail.lm2(3), deliver.lm2(5) |
| `Post\cursor_to_ref_lmx\next()` | k:parser_service.lm2:195; t:mail.lm2:156; t:mail.lm2:158; t:mail.lm2:160 | NONE | thread_mail.lm2(1), deliver.lm2(1) |
| `Reparent\arena_item_view\preflight()` | t:ownership.lm2:620; t:ownership.lm2:622; t:ownership.lm2:628 | NONE | NONE |
| `Reparent\arena_item_view\prepare()` | t:ownership.lm2:622 | NONE | NONE |
| `Reparent\child\preflight()` | t:ownership.lm2:584; t:ownership.lm2:589 | NONE | NONE |
| `Reparent\child\prepare()` | t:ownership.lm2:584; t:ownership.lm2:594; t:ownership.lm2:599 | NONE | NONE |
| `Reparent\child_proposed\preflight()` | t:ownership.lm2:477; t:ownership.lm2:506; t:ownership.lm2:676; t:ownership.lm2:849 | NONE | orphan.lm2(1), thread.lm2(1) |
| `Reparent\child_proposed\prepare()` | t:ownership.lm2:481; t:ownership.lm2:676 | NONE | NONE |
| `RunningLane\arena_schedule\start()` | k:parser_service.lm2:50; k:translation_service.lm2:141 | running.lm2(2) | manager_running.lm2(1) |
| `Schedule\item_now\wait()` | k:parser_service.lm2:48; k:translation_service.lm2:134 | running.lm2(2) | executor.lm2(2), orphan.lm2(1) |
| `Schedule\item_to_ref_ScheduleFields\fields()` | k:parser_service.lm2:188; k:translation_service.lm2:78; k:translation_service.lm2:143; t:executor.lm2:17; t:executor.lm2:45; t:executor.lm2:178; t:executor.lm2:228; t:executor.lm2:316; t:executor.lm2:382; t:orphan_carry.lm2:14; t:translation_service_start.lm2:47 | orphan_print_after_adopt.lm2(1) | running_lane.lm2(4), manager_running.lm2(1), thread.lm2(7), turn.lm2(1), settle.lm2(2), manager.lm2(4), executor.lm2(1) |
| `Settle\item\ready()` | t:ownership.lm2:713; t:thread.lm2:122; t:thread.lm2:153; t:thread.lm2:157; t:thread.lm2:183; t:thread.lm2:187; t:thread.lm2:245; t:thread.lm2:267 | NONE | settle.lm2(1), executor.lm2(2), orphan.lm2(1) |
| `Settle\item_arena_deadline\one_level()` | t:definition_collision_check.lm2:29; t:definition_unreached_check.lm2:28; t:flat_driver.lm2:26; t:flat_unit_probe.lm2:25; t:forms.lm2:25; t:l1_binding_jump.lm2:29; t:l1_callee.lm2:26; t:l1_control_flow.lm2:30; t:l1_emit_decl.lm2:29; t:l1_emit_expr.lm2:25; t:l1_emit_fn.lm2:27; t:l1_emit_header.lm2:45; t:l1_emit_stmt.lm2:26; t:l1_graph.lm2:30; t:l1_receivers.lm2:23; t:l1_state.lm2:24; t:l1_text.lm2:24; t:l1_two_routes.lm2:35; t:l1_unit.lm2:25; t:lower.lm2:43; t:lower_case.lm2:30; t:lower_control_roundtrip.lm2:31; t:lower_draft.lm2:25; t:lower_run.lm2:25; t:ownership.lm2:766; t:ownership.lm2:817; t:parser_random.lm2:69; t:parser_set.lm2:134; t:printer.lm2:43; t:recipe.lm2:27; t:thread.lm2:305 | NONE | executor.lm2(1), thread.lm2(1) |
| `Settle\item_arena_now\children()` | t:executor.lm2:92; t:executor.lm2:110; t:ownership.lm2:715; t:thread.lm2:228 | NONE | thread.lm2(1) |
| `Settle\parent_parent_arena_child_now\one()` | t:thread.lm2:282; t:thread.lm2:365; t:thread.lm2:373; t:thread.lm2:378 | NONE | executor.lm2(1) |
| `ThreadMail\arena_item\close()` | k:parser_service.lm2:42; k:translation_service.lm2:164; t:definition_collision_check.lm2:21; t:definition_collision_check.lm2:29; t:definition_unreached_check.lm2:20; t:definition_unreached_check.lm2:28; t:flat_driver.lm2:26; t:flat_unit_probe.lm2:25; t:forms.lm2:25; t:l1_binding_jump.lm2:22; t:l1_binding_jump.lm2:29; t:l1_callee.lm2:26; t:l1_control_flow.lm2:23; t:l1_control_flow.lm2:30; t:l1_emit_decl.lm2:29; t:l1_emit_expr.lm2:25; t:l1_emit_fn.lm2:27; t:l1_emit_header.lm2:45; t:l1_emit_stmt.lm2:26; t:l1_graph.lm2:30; t:l1_receivers.lm2:23; t:l1_state.lm2:24; t:l1_text.lm2:24; t:l1_two_routes.lm2:35; t:l1_unit.lm2:25; t:lower.lm2:25; t:lower.lm2:43; t:lower_case.lm2:30; t:lower_control_roundtrip.lm2:24; t:lower_control_roundtrip.lm2:31; t:lower_draft.lm2:25; t:lower_run.lm2:25; t:mail.lm2:21; t:mail.lm2:222; t:mail.lm2:326; t:mail.lm2:370; t:mail.lm2:460; t:ownership.lm2:120; t:parser_random.lm2:69; t:parser_set.lm2:134; t:printer.lm2:43; t:recipe.lm2:27; t:thread.lm2:82; t:translation_service.lm2:33; t:translation_service.lm2:36 | running.lm2(3), thread_leave.lm2(1), callback.lm2(7), lower-array-actual.txt(1) | orphan.lm2(1), executor.lm2(2), deliver.lm2(1), settle.lm2(1) |
| `ThreadMail\arena_item_model_admit_result\select()` | t:mail.lm2:243; t:mail.lm2:249; t:mail.lm2:255 | NONE | NONE |
| `ThreadMail\arena_item_target_donor_queue\accept()` | k:parser_service.lm2:174; k:translation_packet.lm2:128; t:executor_mail.lm2:52; t:mail.lm2:111; t:mail.lm2:173; t:translation_service_mail.lm2:96; t:translation_service_start.lm2:112 | child.lm2(1) | executor_mail.lm2(1), deliver.lm2(2) |
| `ThreadMail\item\take()` | t:mail.lm2:251 | NONE | NONE |
| `ThreadMail\item_queue_to_ref_lmx\take()` | k:parser_service.lm2:61; k:translation_service.lm2:182; t:executor_mail.lm2:16; t:mail.lm2:128; t:mail.lm2:189; t:mail.lm2:312; t:mail.lm2:427; t:mail.lm2:439; t:translation_service_mail.lm2:135 | NONE | executor_mail.lm2(1) |
| `ThreadMail\item_queue_to_size_t\count()` | t:executor_mail.lm2:85; t:executor_mail.lm2:101; t:executor_mail.lm2:127; t:executor_mail.lm2:149; t:mail.lm2:175; t:mail.lm2:423; t:mail.lm2:452 | child.lm2(2) | executor_mail.lm2(1) |
| `Thread\arena_graph_limit\create()` | k:parser_service.lm2:37; k:translation_service.lm2:128; t:definition_collision_check.lm2:15; t:definition_unreached_check.lm2:14; t:flat_driver.lm2:18; t:flat_unit_probe.lm2:17; t:forms.lm2:17; t:l1_binding_jump.lm2:16; t:l1_callee.lm2:18; t:l1_control_flow.lm2:17; t:l1_emit_decl.lm2:17; t:l1_emit_expr.lm2:17; t:l1_emit_fn.lm2:19; t:l1_emit_header.lm2:31; t:l1_emit_stmt.lm2:18; t:l1_graph.lm2:16; t:l1_receivers.lm2:15; t:l1_state.lm2:16; t:l1_text.lm2:16; t:l1_two_routes.lm2:27; t:l1_unit.lm2:17; t:lower.lm2:19; t:lower.lm2:35; t:lower_case.lm2:22; t:lower_control_roundtrip.lm2:18; t:lower_draft.lm2:17; t:lower_run.lm2:17; t:mail.lm2:37; t:ownership.lm2:108; t:ownership.lm2:660; t:parser_random.lm2:24; t:parser_set.lm2:105; t:printer.lm2:20; t:recipe.lm2:17; t:thread.lm2:67; t:thread.lm2:257; t:translation_service.lm2:25; t:translation_service.lm2:26 | lower-array-actual.txt(1), child.lm2(1), collect_current.lm2(1), callback.lm2(6), running.lm2(11), thread_leave.lm2(2) | deliver.lm2(1), executor.lm2(1) |
| `Thread\arena_graph_limit_view\create()` | t:ownership.lm2:663 | NONE | child.lm2(1) |
| `Thread\arena_parent_child\add()` | k:parser_service.lm2:41; k:translation_service.lm2:137; t:mail.lm2:388; t:ownership.lm2:168; t:ownership.lm2:194; t:ownership.lm2:229; t:ownership.lm2:462; t:ownership.lm2:532; t:ownership.lm2:555; t:ownership.lm2:575; t:ownership.lm2:668; t:ownership.lm2:699; t:ownership.lm2:741; t:ownership.lm2:756; t:ownership.lm2:788; t:ownership.lm2:879; t:thread.lm2:133; t:thread.lm2:169; t:thread.lm2:201; t:thread.lm2:277; t:thread.lm2:298; t:thread.lm2:333; t:thread.lm2:335; t:thread.lm2:355 | running.lm2(3) | NONE |
| `Thread\arena_parent_child\addable()` | t:thread.lm2:327; t:thread.lm2:329; t:thread.lm2:333 | NONE | child.lm2(1), orphan.lm2(1) |
| `Thread\arena_parent_child_row\append()` | t:thread.lm2:331 | NONE | orphan.lm2(1), child.lm2(1) |
| `Thread\arena_parent_child_to_ref_lmx\prepare()` | t:thread.lm2:331 | NONE | orphan.lm2(1) |
| `Thread\arena_parent_count\reserve()` | k:translation_service.lm2:137 | NONE | child.lm2(1) |
| `Thread\child_parent\move()` | t:ownership.lm2:201; t:ownership.lm2:479; t:ownership.lm2:506; t:ownership.lm2:681 | NONE | NONE |
| `Thread\item\make_current()` | t:definition_collision_check.lm2:26; t:definition_collision_check.lm2:28; t:definition_unreached_check.lm2:25; t:definition_unreached_check.lm2:27; t:flat_driver.lm2:23; t:flat_driver.lm2:25; t:flat_unit_probe.lm2:22; t:flat_unit_probe.lm2:24; t:forms.lm2:22; t:forms.lm2:24; t:l1_binding_jump.lm2:26; t:l1_binding_jump.lm2:28; t:l1_callee.lm2:23; t:l1_callee.lm2:25; t:l1_control_flow.lm2:27; t:l1_control_flow.lm2:29; t:l1_emit_decl.lm2:22; t:l1_emit_decl.lm2:28; t:l1_emit_expr.lm2:22; t:l1_emit_expr.lm2:24; t:l1_emit_fn.lm2:24; t:l1_emit_fn.lm2:26; t:l1_emit_header.lm2:36; t:l1_emit_header.lm2:44; t:l1_emit_stmt.lm2:23; t:l1_emit_stmt.lm2:25; t:l1_graph.lm2:21; t:l1_graph.lm2:29; t:l1_receivers.lm2:20; t:l1_receivers.lm2:22; t:l1_state.lm2:21; t:l1_state.lm2:23; t:l1_text.lm2:21; t:l1_text.lm2:23; t:l1_two_routes.lm2:32; t:l1_two_routes.lm2:34; t:l1_unit.lm2:22; t:l1_unit.lm2:24; t:lower.lm2:22; t:lower.lm2:24; t:lower.lm2:40; t:lower.lm2:42; t:lower_case.lm2:27; t:lower_case.lm2:29; t:lower_control_roundtrip.lm2:28; t:lower_control_roundtrip.lm2:30; t:lower_draft.lm2:22; t:lower_draft.lm2:24; t:lower_run.lm2:22; t:lower_run.lm2:24; t:parser_random.lm2:29; t:parser_random.lm2:68; t:parser_set.lm2:108; t:parser_set.lm2:133; t:printer.lm2:31; t:printer.lm2:41; t:recipe.lm2:24; t:recipe.lm2:26 | callback.lm2(8), running.lm2(12), thread_leave.lm2(2), l1_unit_file.lm2(2), collect_current.lm2(2), tool_entry.lm2(2), lower-array-actual.txt(2) | thread.lm2(7), executor.lm2(3), callback.lm2(2) |
| `Thread\item_entry\bind()` | t:executor.lm2:201 | running.lm2(2) | executor.lm2(1) |
| `Thread\item_entry_now\turn()` | t:mail.lm2:421; t:thread.lm2:216; t:thread.lm2:239; t:thread.lm2:245; t:thread.lm2:261 | running.lm2(3) | NONE |
| `Thread\item_index\at()` | t:ownership.lm2:64; t:ownership.lm2:543; t:ownership.lm2:561; t:ownership.lm2:746; t:ownership.lm2:986; t:parser_service.lm2:22; t:thread.lm2:331; t:thread.lm2:338 | running.lm2(1) | manager_running.lm2(2), manager.lm2(1), settle.lm2(3), orphan.lm2(3), reparent.lm2(1) |
| `Thread\item_now\close()` | t:thread.lm2:150; t:thread.lm2:153; t:thread.lm2:176; t:thread.lm2:180; t:thread.lm2:183 | NONE | orphan.lm2(1), settle.lm2(1) |
| `Thread\item_now\poll_children()` | t:thread.lm2:140; t:thread.lm2:142; t:thread.lm2:172 | NONE | turn.lm2(1), settle.lm2(1) |
| `Thread\item_now_deadline\request()` | t:ownership.lm2:710; t:thread.lm2:146; t:thread.lm2:176 | NONE | settle.lm2(1), orphan.lm2(1) |
| `Thread\item_ticks_now\step()` | t:executor.lm2:254; t:executor.lm2:265; t:executor.lm2:287; t:executor.lm2:295; t:executor.lm2:318; t:executor.lm2:320 | running.lm2(4) | executor.lm2(1), manager.lm2(1), running_lane.lm2(1) |
| `Thread\item_to_int\enter()` | t:executor.lm2:66; t:executor.lm2:84; t:executor.lm2:96; t:executor.lm2:103; t:executor.lm2:181; t:executor.lm2:190; t:executor.lm2:233; t:executor.lm2:243; t:executor.lm2:269; t:executor.lm2:278; t:orphan_carry.lm2:19; t:orphan_carry.lm2:29; t:ownership.lm2:262; t:ownership.lm2:831; t:ownership.lm2:866; t:ownership.lm2:913; t:ownership.lm2:950 | thread_leave.lm2(1), orphan_print_after_adopt.lm2(2) | executor.lm2(1) |
| `Thread\item_to_int\give_back()` | t:orphan_carry.lm2:36; t:thread.lm2:226 | NONE | settle.lm2(1), orphan.lm2(1) |
| `Thread\item_to_int\lane_ended()` | t:parser_service.lm2:22 | NONE | executor.lm2(1), settle.lm2(2), orphan.lm2(1) |
| `Thread\item_to_int\leave()` | t:executor.lm2:72; t:executor.lm2:87; t:executor.lm2:100; t:executor.lm2:106; t:executor.lm2:184; t:executor.lm2:193; t:executor.lm2:238; t:executor.lm2:246; t:executor.lm2:273; t:executor.lm2:281; t:orphan_carry.lm2:24; t:orphan_carry.lm2:32; t:ownership.lm2:118; t:ownership.lm2:272; t:ownership.lm2:710; t:ownership.lm2:876; t:ownership.lm2:919; t:ownership.lm2:960; t:thread.lm2:155; t:thread.lm2:185 | thread_leave.lm2(1), orphan_print_after_adopt.lm2(2) | executor.lm2(1) |
| `Thread\item_to_int\relinquish()` | t:executor.lm2:90; t:executor.lm2:108; t:ownership.lm2:710; t:thread.lm2:157; t:thread.lm2:187; t:thread.lm2:245; t:thread.lm2:264 | NONE | manager.lm2(1), running_lane.lm2(2), executor.lm2(1) |
| `Thread\item_to_int\running()` | k:parser_service.lm2:204; k:translation_service.lm2:95; t:executor.lm2:133; t:executor.lm2:136; t:executor.lm2:145; t:executor.lm2:254; t:executor.lm2:318; t:executor.lm2:320; t:ownership.lm2:758; t:thread.lm2:144; t:thread.lm2:174; t:thread.lm2:208; t:thread.lm2:210; t:thread.lm2:214; t:thread.lm2:247 | running.lm2(1) | manager.lm2(1), running_lane.lm2(3), executor.lm2(1) |
| `Thread\item_to_ref_KernelArena\arena()` | k:parser_service.lm2:174; k:translation_packet.lm2:122; k:translation_packet.lm2:128; k:translation_service.lm2:75; k:translation_service.lm2:118; t:executor.lm2:114; t:executor_mail.lm2:14; t:executor_mail.lm2:23; t:ownership.lm2:770; t:ownership.lm2:827; t:parser_service.lm2:43; t:thread.lm2:223; t:thread.lm2:230; t:translation_service_start.lm2:32; t:translation_service_start.lm2:45; t:translation_service_start.lm2:112 | running.lm2(2), callback.lm2(1) | settle.lm2(3), graph_transfer.lm2(1), callback.lm2(3), orphan.lm2(4), thread_mail.lm2(1), turn.lm2(1), reparent.lm2(9), child.lm2(1), manager.lm2(1), stub.lm2(1), lowered.lm2(2), deliver.lm2(5) |
| `Thread\item_to_ref_ThreadFields\fields()` | k:parser_service.lm2:154; k:parser_service.lm2:187; k:service.lm2:316; k:translation_service.lm2:77; t:executor.lm2:16; t:executor.lm2:43; t:executor.lm2:44; t:executor.lm2:76; t:executor.lm2:102; t:executor.lm2:176; t:executor.lm2:186; t:executor.lm2:198; t:executor.lm2:226; t:executor.lm2:240; t:executor.lm2:253; t:executor.lm2:275; t:executor.lm2:339; t:executor.lm2:361; t:executor_mail.lm2:67; t:executor_mail.lm2:129; t:mail.lm2:14; t:mail.lm2:200; t:mail.lm2:266; t:mail.lm2:397; t:orphan_carry.lm2:12; t:orphan_carry.lm2:26; t:ownership.lm2:119; t:ownership.lm2:232; t:ownership.lm2:274; t:ownership.lm2:712; t:ownership.lm2:743; t:ownership.lm2:760; t:ownership.lm2:810; t:ownership.lm2:811; t:ownership.lm2:882; t:ownership.lm2:883; t:ownership.lm2:922; t:ownership.lm2:923; t:ownership.lm2:962; t:parser_service.lm2:62; t:thread.lm2:19; t:thread.lm2:32; t:thread.lm2:79; t:thread.lm2:135; t:thread.lm2:171; t:thread.lm2:204; t:thread.lm2:205; t:thread.lm2:220; t:thread.lm2:238; t:thread.lm2:260; t:thread.lm2:279; t:thread.lm2:301; t:thread.lm2:302; t:thread.lm2:323; t:thread.lm2:324; t:thread.lm2:325; t:thread.lm2:357; t:translation_service_mail.lm2:79; t:translation_service_start.lm2:59 | tool_entry.lm2(1), running.lm2(12), callback.lm2(1), orphan_print_after_adopt.lm2(2) | collection.lm2(1), thread.lm2(1), stub.lm2(1), executor.lm2(10), thread_mail.lm2(6), callback.lm2(3), settle.lm2(4), deliver.lm2(2), orphan.lm2(5), child.lm2(10), turn.lm2(2) |
| `Thread\item_to_ref_lmx\children()` | k:translation_service.lm2:120; t:mail.lm2:407; t:ownership.lm2:535; t:ownership.lm2:546; t:ownership.lm2:557; t:ownership.lm2:564; t:ownership.lm2:884; t:ownership.lm2:974; t:thread.lm2:326 | NONE | orphan.lm2(1) |
| `Thread\item_to_ref_lmx\manager()` | t:executor.lm2:127 | running.lm2(1) | settle.lm2(1), orphan.lm2(1) |
| `Thread\item_to_ref_lmx\parent()` | t:executor.lm2:53; t:executor.lm2:74; t:executor_mail.lm2:27; t:ownership.lm2:62; t:ownership.lm2:63; t:ownership.lm2:175; t:ownership.lm2:208; t:ownership.lm2:211; t:ownership.lm2:247; t:ownership.lm2:250; t:ownership.lm2:504; t:ownership.lm2:508; t:ownership.lm2:587; t:ownership.lm2:594; t:ownership.lm2:599; t:ownership.lm2:679; t:ownership.lm2:704; t:ownership.lm2:746; t:ownership.lm2:758; t:ownership.lm2:770; t:ownership.lm2:821; t:ownership.lm2:886; t:ownership.lm2:986; t:translation_service_start.lm2:43 | NONE | reparent.lm2(3), manager.lm2(2), settle.lm2(1), deliver.lm2(3), orphan.lm2(1), graph_transfer.lm2(2), executor.lm2(1) |
| `Thread\item_to_ref_lmx\schedule()` | k:parser_service.lm2:47; k:parser_service.lm2:188; k:translation_service.lm2:78; k:translation_service.lm2:133; t:executor.lm2:17; t:executor.lm2:45; t:executor.lm2:178; t:executor.lm2:228; t:executor.lm2:316; t:executor.lm2:382; t:orphan_carry.lm2:14; t:translation_service_start.lm2:46 | orphan_print_after_adopt.lm2(1), running.lm2(2) | manager.lm2(1), manager_running.lm2(2), executor.lm2(3) |
| `Thread\item_to_ref_lmx\service()` | t:executor.lm2:61; t:executor.lm2:62; t:executor.lm2:81; t:executor.lm2:196; t:executor.lm2:251; t:executor_mail.lm2:73; t:executor_mail.lm2:74; t:mail.lm2:324; t:orphan_carry.lm2:38; t:orphan_carry.lm2:47; t:ownership.lm2:40; t:ownership.lm2:45; t:ownership.lm2:707; t:ownership.lm2:708; t:ownership.lm2:989; t:thread.lm2:370 | NONE | executor_mail.lm2(1), executor.lm2(1), manager_running.lm2(1), manager.lm2(1), orphan.lm2(2), child.lm2(1) |
| `Thread\item_to_size_t\count()` | t:executor.lm2:70; t:executor.lm2:74; t:executor.lm2:92; t:executor.lm2:110; t:executor.lm2:203; t:executor.lm2:254; t:executor.lm2:263; t:executor.lm2:265; t:executor.lm2:287; t:executor.lm2:289; t:executor.lm2:293; t:executor.lm2:297; t:executor.lm2:436; t:ownership.lm2:56; t:ownership.lm2:57; t:ownership.lm2:175; t:ownership.lm2:208; t:ownership.lm2:247; t:ownership.lm2:290; t:ownership.lm2:479; t:ownership.lm2:704; t:ownership.lm2:717; t:ownership.lm2:725; t:ownership.lm2:729; t:ownership.lm2:746; t:ownership.lm2:758; t:ownership.lm2:768; t:ownership.lm2:819; t:ownership.lm2:821; t:ownership.lm2:886; t:ownership.lm2:937; t:ownership.lm2:968; t:ownership.lm2:977; t:ownership.lm2:986; t:parser_service.lm2:22; t:thread.lm2:216; t:thread.lm2:228; t:thread.lm2:327; t:thread.lm2:329; t:thread.lm2:331; t:thread.lm2:333; t:thread.lm2:335; t:thread.lm2:338; t:thread.lm2:343; t:thread.lm2:378; t:translation_service_start.lm2:35; t:translation_service_start.lm2:38; t:translation_service_start.lm2:43 | running.lm2(2) | settle.lm2(6), reparent.lm2(1), orphan.lm2(4), manager_running.lm2(2), manager.lm2(3) |
| `Thread\item_to_size_t\read()` | t:ownership.lm2:770; t:ownership.lm2:827; t:thread.lm2:148 | NONE | settle.lm2(1) |
| `Thread\parent_child\contains()` | t:executor.lm2:53; t:executor.lm2:136; t:executor.lm2:145; t:executor.lm2:436; t:ownership.lm2:479; t:ownership.lm2:508; t:ownership.lm2:704; t:ownership.lm2:725; t:thread.lm2:365; t:thread.lm2:373; t:translation_service_start.lm2:43 | NONE | deliver.lm2(1), manager.lm2(2) |
| `Thread\parent_child\keep()` | k:translation_service.lm2:139 | NONE | settle.lm2(1), orphan.lm2(2), executor.lm2(1) |
| `Thread\parent_child\remove()` | k:translation_service.lm2:160; t:mail.lm2:458; t:ownership.lm2:178; t:ownership.lm2:211; t:ownership.lm2:250; t:ownership.lm2:293; t:ownership.lm2:510; t:ownership.lm2:544; t:ownership.lm2:562; t:ownership.lm2:601; t:ownership.lm2:683; t:ownership.lm2:748; t:ownership.lm2:772; t:ownership.lm2:899; t:ownership.lm2:991; t:thread.lm2:161; t:thread.lm2:189; t:thread.lm2:286; t:thread.lm2:308; t:thread.lm2:338; t:thread.lm2:343; t:thread.lm2:345 | running.lm2(3) | settle.lm2(1), orphan.lm2(2), executor.lm2(1) |
| `Thread\ref_lmx\current()` | k:parser_service.lm2:59; k:parser_service.lm2:153; k:translation_map.lm2:14; k:translation_packet.lm2:120; k:translation_service.lm2:75; k:translation_service.lm2:118; k:translation_service.lm2:180; t:definition_collision_check.lm2:25; t:definition_unreached_check.lm2:24; t:executor.lm2:15; t:executor_mail.lm2:13; t:parser_service.lm2:42; t:thread.lm2:18; t:thread.lm2:31; t:thread.lm2:243; t:translation_service_start.lm2:31 | callback.lm2(7), collect_current.lm2(1), running.lm2(15), binding_find_compat.lm2(1), array_snapshot_oom.lm2(1), binding_name_fault.lm2(1), binding_find_fault.lm2(1), thread_leave.lm2(2) | actual_attempt.lm2(1), executor.lm2(1), array_snapshot.lm2(1), callback.lm2(3), thread.lm2(2), lowered.lm2(2), collection.lm2(1), deliver.lm2(1), walk.lm2(1) |
| `Turn\item_now_body_status\finish()` | t:executor.lm2:72; t:executor.lm2:87; t:executor.lm2:100; t:executor.lm2:106; t:executor.lm2:184; t:executor.lm2:193; t:executor.lm2:238; t:executor.lm2:246; t:executor.lm2:273; t:executor.lm2:281; t:orphan_carry.lm2:24; t:orphan_carry.lm2:32; t:ownership.lm2:934; t:thread.lm2:136; t:thread.lm2:142; t:thread.lm2:172; t:thread.lm2:206; t:thread.lm2:210 | orphan_print_after_adopt.lm2(2) | thread.lm2(1) |

## Summary

- Table 1: 23 scope-A rows (1A); 79 tests that name no scope-A group, in 16 rows (1B); 63 grep lines (1C: 38 Binding / binding log, 3 L1Callee, 22 atomic).
- Table 2: 79 rows.
- Table 3: 124 rows; 83 NONE rows (no test outside set (b) calls the method); 35 of them are also NONE in the kernel column.
