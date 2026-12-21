# Stage B of haiku (the removal of the binding road from the writers)

Folder contents, the state after bridge 2 (the writers and tests that change with B; the other kernel files of this agent are in `dev/k3-work/haiku/kernel-3/`):

- `kernel-3/kernel/l1_emit_expr.lm2`, `l1_emit_stmt.lm2`, `l1_emit_fn.lm2`, `l1_unit.lm2`: the writers with the inputs `calls` and `work` removed, the binding branches, the path scans and the `L1Callee` calls removed. The walk resolves calls; the writer writes the name as it stands.
- `kernel-3/tests/l1_emit_fn.lm2`: the two-group case under a module (`Unit:`), with `every := 1` in place of the work list; the names of the functions are those of `L1_spec 12` by the rule of `l1_cname`.
- `kernel-3/tests/flat_unit_probe.lm2`: the bridge (the group `print` that bound the calls by the old Binding) is out; the flat route (`flat`, `every := 1`) prints the unit; exit codes 9 and 10 (the bridge's) are no longer used.
- `kernel-3/tests/definition_collision_check.lm2`: the four cases that name a generated path (and the exported member) under a module `Unit:`, with the names of `L1_spec 12`; the check lists the functions by `every := 1`, with no work list.

Out with B (in `main`, not in this folder; the lead takes them out in the merge):

- `kernel-3/kernel/l1_callee.lm2` and `kernel-3/tests/l1_callee.lm2` (no caller is left in the writers);
- `kernel-3/tests/definition_unreached_check.lm2` (the walk decides who is in the unit now, not a work list);
- `kernel-3/tests/l1_binding_jump.lm2` and `l1_control_flow.lm2` (out of the gate since stage A).

Leaving with the old lowering (Sonnet's step 2): `kernel-3/tests/lower.lm2`, `lower_case.lm2`, `lower_run.lm2`, `lower_control_roundtrip.lm2`.
