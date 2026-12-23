# smallest translator refusal of a cast to a non-system TYPE name (haiku, 23 December 2026, for fifth)
Candidates c1..c3 (c2 is the control with a system TYPE). Entry Case\run. Translated one at a time with the shared translator on 97f9f1ea9.

## Attempts (23 December, on 97f9f1ea9, one translation each)
- c1_cast_pointer_user_record: `p :@Model (cast: (@Model) 0)` — accepted (exit 0).
- c2_cast_int_system_control: `(cast: (int) 7)` — accepted (exit 0), control.
- c3_cast_value_user_record: `(cast: (Model) 7)` — refused, exit 15: «a form is not written yet: cast run in Case\run». Not written yet: a cast of a value to a Structure name.
- c4_group_formal_pointer_cast: a call error of mine (`Chains\run()` with an extra actual) — exit 11; the output contains «L1Unit prints the unit as the walk left it, without the methods the walk refused», the L1Unit stage is entered for any refused method; not the sentence of the report.
- c5_method_cast_record_pointer: `q :@Chunk (cast: (@Chunk) p)` — accepted (exit 0).
- c6_group_formal_pointer_cast_fixed: a call in the wrong group (my error) — exit 11 «more actuals than inputs 0», not the target.
- c7_group_formal_pointer_cast_same_root: a group with a record-pointer formal and a cast in its method body, as in the acceptance RefusedUnknownTypeInput — accepted (exit 0).
- c8_loop_cast_next: a loop `chunk := (cast: (@Chunk) chunk\next)` — accepted (exit 0).
Result: the sentence «a cast TYPE that is not one system TYPE name is not written in this slice» did NOT reproduce with any candidate. The only refusal found is c3 (cast of a value to a Structure name, exit 15), listed in NOT-WRITTEN-YET-20261223.md.
