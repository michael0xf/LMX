# sonnet — files on top of main (BASE)

Written against BASE (8df88c0af); steps 3 and 4 are one folder. Step 1 and step 2 of the leaving of the old road are on main (67a690eb3, d8bbe80d0). The folder holds, verified by generations EQUAL and the texts of the program EQUAL, natives before/after (against pure main), and the acceptance by the tool:

**Step 3 — the old lowering leaves, with Haiku's B taken as it stands (`GONE` lists the paths):**

- kernel: `lower`, `lower_call`, `lower_callback`, `lower_control`, `lower_ref`, `lower_synth`, `lower_unit`, `lowered`, `translation` (the module `Translation`), `l1_callee`; the records `LowerShapeFact`, `LowerOwner`, `LowerMethod`, `LowerUnit`, `TranslationJob`, `LowerJob` of `layout.lm2` (`LowerText` stays: the walk writes into it).
- tests and reference texts: `lower`, `lower_case`, `lower_draft`, `lower_run`, `lower_control_roundtrip`, `frame_name_check`, `registry_check`, `translation`, `l1_callee`, `definition_unreached_check` and `lower-*.txt`, `translation-*.txt`, `registry_check-reference.txt`; `acceptance.lm2` and `collision_assertions.lm2` lose their lines.
- `kernel/sys.lm2`: `sys.fromLmx` reads by the one reader (`L1Graph\arena_bytes_count\read`, the Reader then the Builder, as the start of a program from the text beside it does); it no longer asks the parser service.
- `bootstrap/check_kernel_draft.py`: the `--lowered` route (`run_lowered`, `LOWERED_ONLY`, `keep_cases`, the case `lower_case` as translator) and the cases whose tests left are out; `batch_fork.py` and `tests/test_*.py` of the bootstrap follow (the three tests of `run_lowered` are removed; the family example is `array`). The Python driver tests that were red on main before this (`test_fixture_inventory` and others: their temp root has no `lmx-dev/kernel-3`) are kept red as they are.
- `.github/workflows/c99-macos.yml` is deleted: both its steps and its execute job rode the draft translator (`--case lower_case`, `c99.py --p5`, the draft's `translation-entries.txt`); nothing of it stands on the ordinary route.
- Haiku's B (`dev/k3-work/haiku/B`): `l1_emit_expr`, `l1_emit_stmt`, `l1_emit_fn`, `l1_unit` and the tests `l1_emit_fn`, `flat_unit_probe`, `definition_collision_check`, as they stand.

**Step 4 — the Binding chain leaves (`GONE`; closes proof 4):**

- kernel: `binding`, `binding_control`, `expression`, `extent`, `typing`, `operator_registry`; `operand.lm2` loses its one method that read the table through a `BindingWalk` (`walk_operation_row_to_int`); `layout.lm2` loses 25 records only these used (`BindingWalk`, `BindingData`, `BindingResult`, ..., `ExpressionWalk`, `RegistryTable`, `RegistryRow`, `KernelRootMark`) and the field `bound :@BindingResult` of `ExpressionSign`.
- tests: `binding`, `binding_draft`, `binding_find_compat`, `binding_find_fault`, `binding_name_fault`, `data_contract`, `expression`, `expression_draft`, `typing`, `s3a_machine`, `static` (the test; the module `Static` stays), `p6_binding_dump`, `onepass_check` and the reference texts `binding-reference.txt`, `expression-reference.txt`, `s3a-machine-reference.txt`. The helpers that live tests still used (the cursor over a reference file, the bytes a name or a text adds, the head of a TYPE as the references write it) are the new `tests/reference_text.lm2` (module `ReferenceText`); `fold`, `forms`, `walk_check` call it; `helper_gates` (Helper's driver) stays with its three checks of the leaving tests (expression, static, typing) cut; `names_index` loses its section 7 (the marks of the old registry).
- `bootstrap/check_kernel_draft.py`: the nine case lines and the three fixture lines of the removed tests; `acceptance_cases.tsv`: the nine cases (54 left).

- `tests/static_rules.lm2` (`StaticRulesCheck`): the test of Static that stays when `tests/static.lm2` leaves: Static is called directly on the 20 nodes of `static-reference.txt` that have an operand of a TYPE of its own (suffixed numbers and typed values), with the values and TYPEs of the reference unchanged (the unary minus is the sign `subtract` with one operand, the code `negation` is `!`); the half that rests on OPEN numbers (unsuffixed) is the fold's and Helper's (OPEN-NUMBER-1217), not here.

**Before step 3, not yet on main (all in the share 9f1b98438 and after):**

- `kernel/unit.lm2` `selected`: the registry `layout:` of the C interface is excluded as `sys.c|layout` only (a module may hold a group `layout` of its own: Scan has one).
- `kernel/walk.lm2`, `kernel/layout.lm2`: a cast to an alias of a signature of another module (`@Calls\Body`, `Body :: @(Calls\body_data)`); the typedef of such an alias is `<Module>_<Alias>`; two fields of `WalkState` (`alias_owner`, `type_mark`).
- `tools/lmx_dev/acceptance_by_tool_wsl.sh` and `acceptance_cases.tsv`: the acceptance by the tool (proof 5), one table of the cases with their expected exits; every refusal is told with its first line.

## Known second reading

The elements of a local Array that is a RECORD (`source :[]int [1 2 3]`, a record with its storage) are still read from the printed text of the record by `array_local` (a small lexer of numbers and strings). The Printer already writes each element as a cell.

The inventory of the old road: `OLD-ROAD-INVENTORY.md`.
