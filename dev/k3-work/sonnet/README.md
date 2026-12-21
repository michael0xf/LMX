# sonnet — files on top of main (BASE)

Written against BASE (8df88c0af). Step 1 and step 2 of the leaving of the old road are on main (67a690eb3, d8bbe80d0). The folder holds, verified by generations EQUAL and the texts of the program EQUAL, natives before/after (against pure main), and the acceptance by the tool:

**Step 3 — the old lowering leaves, with Haiku's B taken as it stands (`GONE` lists the paths):**

- kernel: `lower`, `lower_call`, `lower_callback`, `lower_control`, `lower_ref`, `lower_synth`, `lower_unit`, `lowered`, `translation` (the module `Translation`), `l1_callee`; the records `LowerShapeFact`, `LowerOwner`, `LowerMethod`, `LowerUnit`, `TranslationJob`, `LowerJob` of `layout.lm2` (`LowerText` stays: the walk writes into it).
- tests and reference texts: `lower`, `lower_case`, `lower_draft`, `lower_run`, `lower_control_roundtrip`, `frame_name_check`, `registry_check`, `translation`, `l1_callee`, `definition_unreached_check` and `lower-*.txt`, `translation-*.txt`, `registry_check-reference.txt`; `acceptance.lm2` and `collision_assertions.lm2` lose their lines.
- `kernel/sys.lm2`: `sys.fromLmx` reads by the one reader (`L1Graph\arena_bytes_count\read`, the Reader then the Builder, as the start of a program from the text beside it does); it no longer asks the parser service.
- `bootstrap/check_kernel_draft.py`: the `--lowered` route (`run_lowered`, `LOWERED_ONLY`, `keep_cases`, the case `lower_case` as translator) and the cases whose tests left are out; `batch_fork.py` and `tests/test_*.py` of the bootstrap follow (the three tests of `run_lowered` are removed; the family example is `array`). The Python driver tests that were red on main before this (`test_fixture_inventory` and others: their temp root has no `lmx-dev/kernel-3`) are kept red as they are.
- `.github/workflows/c99-macos.yml` is deleted: both its steps and its execute job rode the draft translator (`--case lower_case`, `c99.py --p5`, the draft's `translation-entries.txt`); nothing of it stands on the ordinary route.
- Haiku's B (`dev/k3-work/haiku/B`): `l1_emit_expr`, `l1_emit_stmt`, `l1_emit_fn`, `l1_unit` and the tests `l1_emit_fn`, `flat_unit_probe`, `definition_collision_check`, as they stand.

**Before step 3, not yet on main (all in the share 9f1b98438 and after):**

- `kernel/unit.lm2` `selected`: the registry `layout:` of the C interface is excluded as `sys.c|layout` only (a module may hold a group `layout` of its own: Scan has one).
- `kernel/walk.lm2`, `kernel/layout.lm2`: a cast to an alias of a signature of another module (`@Calls\Body`, `Body :: @(Calls\body_data)`); the typedef of such an alias is `<Module>_<Alias>`; two fields of `WalkState` (`alias_owner`, `type_mark`).
- `tools/lmx_dev/acceptance_by_tool_wsl.sh` and `acceptance_cases.tsv`: the acceptance by the tool (proof 5), one table of the cases with their expected exits; every refusal is told with its first line.

## Known second reading

The elements of a local Array that is a RECORD (`source :[]int [1 2 3]`, a record with its storage) are still read from the printed text of the record by `array_local` (a small lexer of numbers and strings). The Printer already writes each element as a cell.

The inventory of the old road: `OLD-ROAD-INVENTORY.md`.
