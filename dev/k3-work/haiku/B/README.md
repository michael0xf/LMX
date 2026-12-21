# Stage B of haiku (the removal of the binding road from the writers)

This folder holds the writers of stage B: the expression, statement, function and unit writers with the inputs `calls` and `work`,
the binding branches, the path scans and the `L1Callee` calls removed. The files stand over `main` at the base 8eccfa637 exactly
as `dev/k3-work/haiku/kernel-3/` stands for stage A; they are not built from this folder until stage B is merged.

Going out with stage B (files of main, not in this folder; the lead takes the removal into the merge):
- kernel-3/kernel/l1_callee.lm2 and kernel-3/tests/l1_callee.lm2 (no caller left in the writers)
- kernel-3/tests/l1_binding_jump.lm2 and kernel-3/tests/l1_control_flow.lm2 (stage A: out of the gate)
- kernel-3/tests/definition_unreached_check.lm2 (the work list decides who is in the unit; the walk decides now)

Cases moved to `every := 1` (the rule of the writer that stays): kernel-3/tests/l1_emit_fn.lm2 (its forms with `work := two_work`),
kernel-3/tests/flat_unit_probe.lm2 (its forms with `work`), and kernel-3/tests/definition_collision_check.lm2 (the refusal of two
definitions with one C name).

Leaving with the old lowering (Sonnet's step 2): kernel-3/tests/lower.lm2, lower_case.lm2, lower_run.lm2, lower_control_roundtrip.lm2.
