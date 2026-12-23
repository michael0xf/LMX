# E5/E6 (a local read before anything gives it a value): UNFINISHED, DO NOT MERGE kernel/walk.lm2 and unit.lm2 of this folder (23 December, sonnet)

State: groups `state_unset_to_int` / `state_method_unset_to_int` in walk.lm2 and their call in unit.lm2 (block writer), based on main of 12:00 (baeb25e29).
The tool built from them SEGFAULTS (exit 139) after 5-10 s while translating the kernel (generation 2), in runs 365, 367, 368. Cause not found: no debugger
in the VM. Small programs do not crash. Before the second fix `b :int a` was not seen (the value of a written record is a text, not a cell); not re-probed since.
Cases ready: tests/refused_unset_local, refused_unset_group, unset_then_written.
Next step proposed: bisect by the product-1 tool over single kernel modules, or rewrite as an explicit stack like the need scan (`state_table_to_int\scan`).
