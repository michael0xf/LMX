# Migration of the pointer declaration form `@: name T [value]` -> `@T: name [value]` (plan 29.12 step 5)

Opus's rule (2 December): T is a TYPE word (a primitive row, `c.` types, `[]..`, `@..`); `@: p Model` (a program name) is not touched; description lines and goldens stay. By script
(`migrate_pointer_form.py`, copied beside this file); the rewritten rows are the overlay `dev/pointer_forms/sonnet/s5/tests/graph/`.

48 rows, 75 lines.

| row | line | old | new |
| --- | --- | --- | --- |
| `bind_inner_other_type.lm3` | 11 | `@: x int @y` | `@int: x @y` |
| `bind_place_address_fallback.lm3` | 8 | `@: p int @x` | `@int: p @x` |
| `bind_place_address_free.lm3` | 8 | `@: p int @x` | `@int: p @x` |
| `bind_place_address_own.lm3` | 8 | `@: p int @x` | `@int: p @x` |
| `bind_place_autofill_kind.lm3` | 11 | `@: x int @y` | `@int: x @y` |
| `bind_place_autofill_kind_read.lm3` | 11 | `@: x int @y` | `@int: x @y` |
| `bind_place_code_autofill_kind.lm3` | 12 | `@: x int @y` | `@int: x @y` |
| `checks_data_pointer_null_read.lm3` | 10 | `@: q int @x` | `@int: q @x` |
| `checks_data_pointer_nulled.lm3` | 10 | `@: q int @x` | `@int: q @x` |
| `checks_data_read.lm3` | 10 | `@: q int @x` | `@int: q @x` |
| `checks_data_read_not_reference.lm3` | 10 | `@: pc char @c` | `@char: pc @c` |
| `checks_pointer_nulled_path.lm3` | 8 | `@: q int` | `@int: q` |
| `checks_reference_int_takes_structure.lm3` | 11 | `@: q int @x` | `@int: q @x` |
| `checks_reference_path_int_takes_structure.lm3` | 7 | `@: q int` | `@int: q` |
| `copy_held_state.lm3` | 8 | `@: count_place int @(leaf\data\count)` | `@int: count_place @(leaf\data\count)` |
| `declaration_site_reference.lm3` | 4 | `fn: declaration (@: p int) int (@: p int @(A\x))` | `fn: declaration (@int: p) int (@int: p @(A\x))` |
| `declaration_site_reference.lm3` | 5 | `@: p int @(B\x)` | `@int: p @(B\x)` |
| `declaration_site_reference.lm3` | 8 | `fn: bare (@: p int) int (@: p int @(A\x))` | `fn: bare (@int: p) int (@int: p @(A\x))` |
| `declare_place_reference.lm3` | 6 | `@: p int @i` | `@int: p @i` |
| `deferred_reference_head_refused.lm3` | 8 | `@: p int data[touch()]` | `@int: p data[touch()]` |
| `deferred_reference_places.lm3` | 31 | `@: p int Self[0]` | `@int: p Self[0]` |
| `deferred_reference_places.lm3` | 42 | `@: p int data[touch()]` | `@int: p data[touch()]` |
| `deferred_reference_places.lm3` | 47 | `@: p int data[1]` | `@int: p data[1]` |
| `deferred_reference_places.lm3` | 56 | `@: p int data[touch()]` | `@int: p data[touch()]` |
| `deferred_reference_places.lm3` | 59 | `@: p int data[1]` | `@int: p data[1]` |
| `deferred_reference_read_refused.lm3` | 9 | `@: p int data[touch()]` | `@int: p data[touch()]` |
| `deferred_reference_type_refused.lm3` | 21 | `@: p int data[touch()]` | `@int: p data[touch()]` |
| `indirect_int.lm3` | 21 | `@: p int @i` | `@int: p @i` |
| `k3_reference_places.lm3` | 8 | `@: typed int` | `@int: typed` |
| `known_assignment.lm3` | 9 | `@: p int @i` | `@int: p @i` |
| `marks_ref_code_private.lm3` | 16 | `private: @: p int @x` | `private: @int: p @x` |
| `marks_ref_code_public.lm3` | 15 | `@: p int @x` | `@int: p @x` |
| `merge_reference.lm3` | 8 | `@: R merge(M; N; (@: p int @N\a))` | `@: R merge(M; N; (@int: p @N\a))` |
| `merge_reference.lm3` | 9 | `@: S merge(M; (@: p int @N\a); N)` | `@: S merge(M; (@int: p @N\a); N)` |
| `physical_reference_int_refused.lm3` | 23 | `@: p int` | `@int: p` |
| `physical_reference_records.lm3` | 8 | `@: ip int @j` | `@int: ip @j` |
| `physical_reference_records.lm3` | 11 | `@: ip int @i` | `@int: ip @i` |
| `physical_reference_structure_refused.lm3` | 27 | `@: p int data[touch()]` | `@int: p data[touch()]` |
| `physical_reference_structure_refused.lm3` | 30 | `@: p int` | `@int: p` |
| `physical_reference_type_only.lm3` | 23 | `@: p int @i` | `@int: p @i` |
| `physical_reference_type_only.lm3` | 26 | `@: p int` | `@int: p` |
| `received_structure_values.lm3` | 43 | `@: pointer int Numbers[touch() - 6]` | `@int: pointer Numbers[touch() - 6]` |
| `received_structure_values.lm3` | 45 | `@: twin int pointer` | `@int: twin pointer` |
| `reference_int_work.lm3` | 5 | `@: q int @(data\x)` | `@int: q @(data\x)` |
| `reference_int_work.lm3` | 10 | `@: r int @(data\x)` | `@int: r @(data\x)` |
| `reference_state_in_frame.lm3` | 4 | `@: typed int` | `@int: typed` |
| `reference_state_in_frame.lm3` | 6 | `@: untouched_int int` | `@int: untouched_int` |
| `root_frame_snapshots.lm3` | 26 | `@: p int @left` | `@int: p @left` |
| `root_frame_snapshots.lm3` | 33 | `@: address int @value` | `@int: address @value` |
| `saved_address.lm3` | 9 | `@: p int @i` | `@int: p @i` |
| `saved_address_unfilled.lm3` | 3 | `@: p int @i` | `@int: p @i` |
| `scan_free_name_address_assigned.lm3` | 13 | `@: p int` | `@int: p` |
| `scan_free_name_address_first_use.lm3` | 13 | `@: p int @x` | `@int: p @x` |
| `slot_atom_copy.lm3` | 7 | `@: p int @j` | `@int: p @j` |
| `slot_atom_copy.lm3` | 31 | `@: result int data\made\data[0]` | `@int: result data\made\data[0]` |
| `slot_fact_growth.lm3` | 15 | `@: p int @j` | `@int: p @j` |
| `struct_index.lm3` | 11 | `@: p int S[0]` | `@int: p S[0]` |
| `struct_index.lm3` | 40 | `@: q int S[0]` | `@int: q S[0]` |
| `struct_index.lm3` | 43 | `@: r int S[1]` | `@int: r S[1]` |
| `struct_index.lm3` | 70 | `@: observed_p int main\data\p` | `@int: observed_p main\data\p` |
| `struct_index.lm3` | 71 | `@: observed_q int main\data\q` | `@int: observed_q main\data\q` |
| `struct_index.lm3` | 72 | `@: observed_r int main\data\r` | `@int: observed_r main\data\r` |
| `typeof.lm3` | 7 | `@: p int @i` | `@int: p @i` |
| `uninit_reference_merge.lm3` | 9 | `@: p int @(Source\x)` | `@int: p @(Source\x)` |
| `uninit_reference_merge.lm3` | 10 | `@: Mixed merge((@: p int; int: q touch()))` | `@: Mixed merge((@int: p; int: q touch()))` |
| `uninit_reference_missing.lm3` | 5 | `fn: take (@: p int) int` | `fn: take (@int: p) int` |
| `uninit_reference_places.lm3` | 3 | `@: S (int: x 10; int: y 20; @: p int)` | `@: S (int: x 10; int: y 20; @int: p)` |
| `uninit_reference_places.lm3` | 5 | `@: spare int` | `@int: spare` |
| `uninit_reference_places.lm3` | 6 | `end: @` | `(the line is removed)` |
| `uninit_reference_places.lm3` | 12 | `@: p int @(data\x)` | `@int: p @(data\x)` |
| `uninit_reference_places.lm3` | 14 | `@: p int @(data\y)` | `@int: p @(data\y)` |
| `uninit_reference_places.lm3` | 16 | `@: p int` | `@int: p` |
| `uninit_reference_places.lm3` | 23 | `fn: take (@: p int; int: x 0; int: y 0) int` | `fn: take (@int: p; int: x 0; int: y 0) int` |
| `uninit_reference_visibility.lm3` | 16 | `@: p int` | `@int: p` |
| `uninit_reference_wrong.lm3` | 6 | `fn: take (@: p int) int` | `fn: take (@int: p) int` |

## The rows on a4b, old text and new text (`graph_trans-prod.exe 0 entry 0 -- run SRC 1`, the set's command)

Every new line builds on a4b (48 of 48 rows build). `old` and `new` are the answers of the interpreter (`ok` = no answer line). An answer that moves is the row meeting the NEW form's semantics on a4b, not the migration: `3 -> ok` is the misread of the old two-field record by 4b gone; the others are rows to watch at the next build. The goldens are unchanged: `golden old text` says which goldens still print the old line (their rows fail the print comparison, as before).

| row | old | new | builds | golden old text |
| --- | --- | --- | --- | --- |
| `bind_inner_other_type.lm3` | 3 | ok | yes | no |
| `bind_place_address_fallback.lm3` | 3 | ok | yes | yes |
| `bind_place_address_free.lm3` | 3 | ok | yes | yes |
| `bind_place_address_own.lm3` | 3 | ok | yes | yes |
| `bind_place_autofill_kind.lm3` | 3 | ok | yes | yes |
| `bind_place_autofill_kind_read.lm3` | 3 | 5 | yes | yes |
| `bind_place_code_autofill_kind.lm3` | 3 | 5 | yes | yes |
| `checks_data_pointer_null_read.lm3` | 4 | 4 | yes | yes |
| `checks_data_pointer_nulled.lm3` | 4 | 4 | yes | yes |
| `checks_data_read.lm3` | ok | 2 | yes | yes |
| `checks_data_read_not_reference.lm3` | 2 | 3 | yes | yes |
| `checks_pointer_nulled_path.lm3` | 3 | 3 | yes | yes |
| `checks_reference_int_takes_structure.lm3` | 4 | 4 | yes | yes |
| `checks_reference_path_int_takes_structure.lm3` | 3 | 4 | yes | yes |
| `copy_held_state.lm3` | ok | 5 | yes | yes |
| `declaration_site_reference.lm3` | 4 | 3 | yes | yes |
| `declare_place_reference.lm3` | 3 | 8 | yes | no |
| `deferred_reference_head_refused.lm3` | 5 | 5 | yes | yes |
| `deferred_reference_places.lm3` | 3 | 3 | yes | yes |
| `deferred_reference_read_refused.lm3` | 5 | 5 | yes | yes |
| `deferred_reference_type_refused.lm3` | 3 | 3 | yes | no |
| `indirect_int.lm3` | 3 | ok | yes | yes |
| `k3_reference_places.lm3` | 3 | rc1 | yes | yes |
| `known_assignment.lm3` | 3 | 4 | yes | yes |
| `marks_ref_code_private.lm3` | 3 | ok | yes | no |
| `marks_ref_code_public.lm3` | 3 | ok | yes | yes |
| `merge_reference.lm3` | ok | 5 | yes | yes |
| `physical_reference_int_refused.lm3` | 3 | 3 | yes | yes |
| `physical_reference_records.lm3` | 3 | 5 | yes | yes |
| `physical_reference_structure_refused.lm3` | 3 | 3 | yes | yes |
| `physical_reference_type_only.lm3` | 3 | 3 | yes | yes |
| `received_structure_values.lm3` | 11 | 11 | yes | yes |
| `reference_int_work.lm3` | 3 | 4 | yes | yes |
| `reference_state_in_frame.lm3` | 3 | 11 | yes | yes |
| `root_frame_snapshots.lm3` | 3 | ok | yes | yes |
| `saved_address.lm3` | 3 | ok | yes | yes |
| `saved_address_unfilled.lm3` | 3 | ok | yes | yes |
| `scan_free_name_address_assigned.lm3` | 3 | ok | yes | yes |
| `scan_free_name_address_first_use.lm3` | 3 | ok | yes | yes |
| `slot_atom_copy.lm3` | 4 | 4 | yes | yes |
| `slot_fact_growth.lm3` | 4 | 4 | yes | yes |
| `struct_index.lm3` | 11 | 2 | yes | yes |
| `typeof.lm3` | 3 | 11 | yes | yes |
| `uninit_reference_merge.lm3` | 11 | 11 | yes | yes |
| `uninit_reference_missing.lm3` | ok | ok | yes | yes |
| `uninit_reference_places.lm3` | 11 | 11 | yes | yes |
| `uninit_reference_visibility.lm3` | 11 | 11 | yes | yes |
| `uninit_reference_wrong.lm3` | 4 | 4 | yes | yes |
