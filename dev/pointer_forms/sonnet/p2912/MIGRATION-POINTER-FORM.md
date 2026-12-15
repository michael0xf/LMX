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

## The goldens (`.expected`): the declaration lines follow the text (Opus, 2 December)

The print is canonical from the record: a typed pointer prints `@T: name [value]`, and inside a statement `(@T name value)`. Same rule, by `migrate_goldens.py`; nothing else in a golden changes. Only the goldens of the migrated rows move. Overlay `dev/pointer_forms/sonnet/s5/tests/graph/*.expected`.

47 goldens, 77 lines.

| golden | line | old | new |
| --- | --- | --- | --- |
| `bind_inner_other_type.expected` | 9 | `if: 1 ((@ x int (@ y)))` | `if: 1 ((@int x (@ y)))` |
| `bind_place_address_fallback.expected` | 7 | `@: p int (@ x)` | `@int: p (@ x)` |
| `bind_place_address_free.expected` | 7 | `@: p int (@ x)` | `@int: p (@ x)` |
| `bind_place_address_own.expected` | 7 | `@: p int (@ x)` | `@int: p (@ x)` |
| `bind_place_autofill_kind.expected` | 11 | `@: x int (@ y)` | `@int: x (@ y)` |
| `bind_place_autofill_kind_read.expected` | 11 | `@: x int (@ y)` | `@int: x (@ y)` |
| `bind_place_code_autofill_kind.expected` | 12 | `@: x int (@ y)` | `@int: x (@ y)` |
| `checks_data_pointer_null_read.expected` | 8 | `@: q int (@ x)` | `@int: q (@ x)` |
| `checks_data_pointer_nulled.expected` | 8 | `@: q int (@ x)` | `@int: q (@ x)` |
| `checks_data_read.expected` | 8 | `@: q int (@ x)` | `@int: q (@ x)` |
| `checks_data_read_not_reference.expected` | 8 | `@: pc char (@ c)` | `@char: pc (@ c)` |
| `checks_pointer_nulled_path.expected` | 5 | `@: q int 0` | `@int: q 0` |
| `checks_reference_int_takes_structure.expected` | 11 | `@: q int (@ x)` | `@int: q (@ x)` |
| `checks_reference_path_int_takes_structure.expected` | 4 | `@: q int` | `@int: q` |
| `copy_held_state.expected` | 11 | `@: count_place int (@ ((leaf \ data) \ count))` | `@int: count_place (@ ((leaf \ data) \ count))` |
| `declaration_site_reference.expected` | 7 | `fn: declaration (@: p int) int (` | `fn: declaration (@int: p) int (` |
| `declaration_site_reference.expected` | 8 | `@: p int (@ (A \ x))` | `@int: p (@ (A \ x))` |
| `declaration_site_reference.expected` | 10 | `@: p int (@ (B \ x))` | `@int: p (@ (B \ x))` |
| `declaration_site_reference.expected` | 13 | `fn: bare (@: p int) int (` | `fn: bare (@int: p) int (` |
| `declaration_site_reference.expected` | 14 | `@: p int (@ (A \ x))` | `@int: p (@ (A \ x))` |
| `deferred_reference_head_refused.expected` | 8 | `@: p int (data [] (touch))` | `@int: p (data [] (touch))` |
| `deferred_reference_places.expected` | 16 | `@: p int (Self [] 0)` | `@int: p (Self [] 0)` |
| `deferred_reference_places.expected` | 27 | `@: p int (data [] (touch))` | `@int: p (data [] (touch))` |
| `deferred_reference_places.expected` | 32 | `@: p int (data [] 1)` | `@int: p (data [] 1)` |
| `deferred_reference_places.expected` | 41 | `@: p int (data [] (touch))` | `@int: p (data [] (touch))` |
| `deferred_reference_places.expected` | 43 | `Writer: (@ p int (data [] 1)) (:= (data \ seen) (\ p))` | `Writer: (@int p (data [] 1)) (:= (data \ seen) (\ p))` |
| `deferred_reference_read_refused.expected` | 8 | `@: p int (data [] (touch))` | `@int: p (data [] (touch))` |
| `deferred_reference_type_refused.expected` | 11 | `Code: (@ p int (data [] (touch))) (:= seen 1)` | `Code: (@int p (data [] (touch))) (:= seen 1)` |
| `indirect_int.expected` | 20 | `@: p int (@ i)` | `@int: p (@ i)` |
| `k3_reference_places.expected` | 4 | `@: typed int` | `@int: typed` |
| `known_assignment.expected` | 5 | `@: p int @i` | `@int: p @i` |
| `marks_ref_code_private.expected` | 14 | `private: (@ p int (@ x))` | `private: (@int p (@ x))` |
| `marks_ref_code_public.expected` | 14 | `@: p int (@ x)` | `@int: p (@ x)` |
| `merge_reference.expected` | 10 | `merge: M N ((@ p int (@ (N \ a))))` | `merge: M N ((@int p (@ (N \ a))))` |
| `merge_reference.expected` | 14 | `merge: M ((@ p int (@ (N \ a)))) N` | `merge: M ((@int p (@ (N \ a)))) N` |
| `merge_reference.expected` | 32 | `@: p int @a` | `@int: p @a` |
| `merge_reference.expected` | 36 | `@: p int @a` | `@int: p @a` |
| `physical_reference_int_refused.expected` | 18 | `@: p int` | `@int: p` |
| `physical_reference_records.expected` | 10 | `@: ip int (@ j)` | `@int: ip (@ j)` |
| `physical_reference_records.expected` | 13 | `@: ip int (@ i)` | `@int: ip (@ i)` |
| `physical_reference_structure_refused.expected` | 15 | `@: p int (data [] (touch))` | `@int: p (data [] (touch))` |
| `physical_reference_structure_refused.expected` | 18 | `@: p int` | `@int: p` |
| `physical_reference_type_only.expected` | 12 | `@: p int (@ i)` | `@int: p (@ i)` |
| `physical_reference_type_only.expected` | 15 | `@: p int` | `@int: p` |
| `received_structure_values.expected` | 69 | `@: pointer int @y` | `@int: pointer @y` |
| `received_structure_values.expected` | 71 | `@: twin int @y` | `@int: twin @y` |
| `reference_int_work.expected` | 4 | `@: q int (@ (data \ x))` | `@int: q (@ (data \ x))` |
| `reference_int_work.expected` | 9 | `@: r int (@ (data \ x))` | `@int: r (@ (data \ x))` |
| `reference_state_in_frame.expected` | 2 | `@: typed int 0` | `@int: typed 0` |
| `reference_state_in_frame.expected` | 4 | `@: untouched_int int` | `@int: untouched_int` |
| `root_frame_snapshots.expected` | 23 | `@: p int (@ right)` | `@int: p (@ right)` |
| `root_frame_snapshots.expected` | 31 | `@: address int (@ value)` | `@int: address (@ value)` |
| `saved_address.expected` | 8 | `@: p int (@ i)` | `@int: p (@ i)` |
| `saved_address_unfilled.expected` | 2 | `@: p int (@ i)` | `@int: p (@ i)` |
| `scan_free_name_address_assigned.expected` | 9 | `@: p int` | `@int: p` |
| `scan_free_name_address_first_use.expected` | 9 | `@: p int (@ x)` | `@int: p (@ x)` |
| `slot_atom_copy.expected` | 14 | `@: p int (@ j)` | `@int: p (@ j)` |
| `slot_atom_copy.expected` | 42 | `@: result int @number` | `@int: result @number` |
| `slot_fact_growth.expected` | 21 | `@: p int (@ j)` | `@int: p (@ j)` |
| `struct_index.expected` | 10 | `@: p int (S [] 0)` | `@int: p (S [] 0)` |
| `struct_index.expected` | 40 | `@: q int (S [] 0)` | `@int: q (S [] 0)` |
| `struct_index.expected` | 43 | `@: r int (S [] 1)` | `@int: r (S [] 1)` |
| `struct_index.expected` | 68 | `@: observed_p int @a` | `@int: observed_p @a` |
| `struct_index.expected` | 69 | `@: observed_q int @j` | `@int: observed_q @j` |
| `struct_index.expected` | 70 | `@: observed_r int @j` | `@int: observed_r @j` |
| `typeof.expected` | 3 | `@: p int @i` | `@int: p @i` |
| `uninit_reference_merge.expected` | 10 | `@: p int (@ (Source \ x))` | `@int: p (@ (Source \ x))` |
| `uninit_reference_merge.expected` | 13 | `@: p int` | `@int: p` |
| `uninit_reference_missing.expected` | 4 | `fn: take (@: p int) int` | `fn: take (@int: p) int` |
| `uninit_reference_places.expected` | 4 | `@: p int` | `@int: p` |
| `uninit_reference_places.expected` | 7 | `@: p int` | `@int: p` |
| `uninit_reference_places.expected` | 13 | `@: p int (@ (data \ x))` | `@int: p (@ (data \ x))` |
| `uninit_reference_places.expected` | 16 | `@: p int (@ (data \ y))` | `@int: p (@ (data \ y))` |
| `uninit_reference_places.expected` | 19 | `@: p int` | `@int: p` |
| `uninit_reference_places.expected` | 27 | `fn: take (@: p int; int: x 0; int: y 0) int` | `fn: take (@int: p; int: x 0; int: y 0) int` |
| `uninit_reference_visibility.expected` | 11 | `@: p int` | `@int: p` |
| `uninit_reference_wrong.expected` | 6 | `fn: take (@: p int) int` | `fn: take (@int: p) int` |

### The canonical print of a reference atom's value (Opus, 2 December)

The record is {type value}; a reference atom prints without a group. The golden line follows the print rule, not a run: `root_frame_snapshots.expected` line with the pointer after its write, `@int: p (@ right)` -> `@int: p @right`. Only that line.

## Verdicts on the rows whose answer moves (judged on a4c's tool, 2 December)

28 rows move their answer on a4c's tool (`mig_check_c.py`; the table of answers is above). `norm` = the answer follows from the rule with the new text; `defect` = the layer; `re-judge` = depends on a fix that is in s5 for a4d but not on a4c.
The comparison with the golden (`mig_golden_cmp.py`) counts the differing lines between the after-print and the migrated golden.

| row | a4c old | a4c new | verdict | basis |
| --- | --- | --- | --- | --- |
| `bind_inner_other_type` | 3 | ok | norm outcome of the new text | The new text builds and runs and its after-print equals the migrated golden (0 differing lines). The old text `@: x int @y` is a void pointer whose written value is the bare name `int` (no declaration gives it): 3 is the norm's answer for that text. |
| `bind_place_address_fallback` | 3 | ok | norm outcome of the new text | Same: prints as its golden, 0 differing lines. |
| `bind_place_address_free` | 3 | ok | norm outcome of the new text | Same: 0 differing lines. |
| `bind_place_address_own` | 3 | ok | norm outcome of the new text | Same: 0 differing lines. |
| `bind_place_autofill_kind` | 3 | ok | norm outcome of the new text | Same: 0 differing lines. |
| `bind_place_autofill_kind_read` | 3 | 5 | norm outcome of the new text | 0 differing lines with the golden; the answer 5 is the read of a pointer that holds no value (absence, Fable 21), the row's subject. |
| `bind_place_code_autofill_kind` | 3 | 5 | norm outcome of the new text | Same: 0 differing lines, answer 5 for the read of an absent pointer. |
| `checks_data_read` | ok | 2 | defect: frame-row opening (step 4e); re-judge on a4d | DATA `@int: q @x` read by name in the code (`k := \q`): the frame row q still holds the declaration record, `lmx_graph_deref_target` answers 2 (the operand is no pointer leaf). gdb: `eval_assignment` -> `deref_target` = 2, `work_load` = 0 without opening. Layer: frame-row read (`lmx_graph_work_load`), fixed by `lmx_graph_work_open_declaration` in 4e. |
| `checks_reference_path_int_takes_structure` | 3 | 4 | norm outcome of the new text | 0 differing lines; the witness's own answer 4 (a pointer to an int refuses an element that holds a Structure). The old 3 was the text read as a void pointer. |
| `copy_held_state` | 3 | ok | norm outcome of the new text (the pointer line); the rest is PNX | `@int: count_place @(leaf\data\count)` builds and is read. The remaining 20 differing lines are the same as with the old text: the golden holds the values that a path read of `@: copied merge(hold\data)` and of the computed members produced by executing them, which PNX withdraws. |
| `declaration_site_reference` | 4 | 3 | row text outside the norm: redeclaration; the text is outside today's norm and is rewritten in the set revision (phase B), not now | The row redeclares `p` three times (the formal of `fn: declaration (@int: p)`, its data `@int: p @(A\x)` and the body `@int: p @(B\x)`); a redeclaration is forbidden since 2 Dec. Both texts end in a refusal (4, 3); the diff against the golden is 8 lines in both. Not a defect of the form: the row has to be rewritten without the redeclaration. |
| `declare_place_reference` | 3 | 8 | norm outcome of the new text | `p: other` after `@int: p @i`: the head is a known place that is no Structure, and the book (forms-declare-or-call) answers 8: such a form declares nothing and assigns nothing. The old 3 was the text read as a void pointer. The row has no golden file. |
| `indirect_int` | 3 | ok | norm outcome of the new text | 0 differing lines with the golden (the old text had 14). |
| `k3_reference_places` | 3 | ok | norm outcome of the new text (the answer); the print is the ruled print error; the text is outside today's norm and is rewritten in the set revision (phase B), not now | The run completes. `sink\Observed\typed := @n` takes the address of the working copy of `n` that the name `n` captures in main's frame; the graph then does not print: `the print: the pointer's target lies in no slot of the printed graph`. That is the outcome ruled in LMX_blog/q/pointer-to-ended-frame-place-print-ruled-20261202.md. The golden's executed values belong to the old world (the address of the graph's n). The row text needs the path form `@(...)` for a graph target, as S4_path_first_write has it. |
| `known_assignment` | 3 | 4 | norm outcome of the new text (the pointer lines); the row fails later for another reason | Without its pointer lines (`@int: p @i`, `\p` reads) the row answers 4 in the same way: the failure is a later construct of the row (`fn: change (@: target Box)`, `root:=int: 7`), not the pointer form. With the new text the pointer lines run. |
| `marks_ref_code_private` | 3 | ok | defect (probable): the mark `private:` over a declaration record; to pin | `private: @int: p @x` in main's code: `peek()` reads `\p` and gets 7 (seen 7, the golden says 0, the name is not visible to the callee). The public twin `marks_ref_code_public` matches its golden. The privacy of a binding is read from the declaration; a class DECLARATION record under the modifier does not carry it. Layer: `lmx_graph_declaration_parts` / `lmx_graph_receiving_view` (binding_private) for class DECLARATION. Needs a pin on a4d. |
| `marks_ref_code_public` | 3 | ok | norm outcome of the new text | 0 differing lines. |
| `merge_reference` | ok | 5 | defect on a4c: 4d's hook opened a computed record on a path; fixed in s5; re-judge on a4d (and PNX) | gdb: `step` -> `binding_read` -> `slot_materialize` -> `eval_value` = 5: the path to `R` (`@: R merge(M; N; (@int: p @N\a))`) opened the record, executing `merge`. a4d has the guard (a record with a computed value stays a record) and no opening in `binding_read`; what the path then gives is PNX (answer 3 in the simulation of ROWS.md). |
| `physical_reference_records` | 3 | 5 | re-judge on a4d (suspect: frame rows of a launched Structure's data) | gdb: `eval_application_value` = 5 inside `call(Self)`: the call launches a Structure whose data holds typed-pointer declaration records (`@int: ip @i`). No pointer function answers a non-zero. Suspect the same frame-row opening (4e); not judged. |
| `reference_int_work` | 3 | 4 | defect: write by name into an unopened frame row; fixed in s5 (db737a13f); re-judge on a4d | gdb: `pointer_assign` = 4 under `eval_assignment` for `q := @(data\y)` with DATA `@int: q @(data\x)`: the row q holds the declaration record, `lmx_graph_place_store_reference` had an arm only for the deferred kind 6. a4d opens the row first. |
| `reference_state_in_frame` | 3 | 11 | norm outcome of the new text (typeof) and the ruled print error | Bisected: the first answer is at `Observed\type_untouched := typeof(Observed[1])`: typeof gives a TypeRef and an int place refuses it (11), as in `typeof`, `uninit_reference_places` (old text 11) and `struct_index`'s old 11. The golden holds the old numeric code. `Observed\typed := @n` also takes the working copy: the print error. |
| `root_frame_snapshots` | 3 | ok | norm outcome of the new text | Differs from the migrated golden by one line, the spelling of a pointer leaf's value: the print gives `@int: p @right`, the golden (rewritten from the old `(@ right)`) `@int: p (@ right)`. The graph keeps no spelling: the golden line follows the print (one line). |
| `saved_address` | 3 | ok | norm outcome of the new text | 0 differing lines. |
| `saved_address_unfilled` | 3 | ok | norm outcome of the new text | 0 differing lines. |
| `scan_free_name_address_assigned` | 3 | ok | norm outcome of the new text | 0 differing lines. |
| `scan_free_name_address_first_use` | 3 | ok | norm outcome of the new text | 0 differing lines. |
| `struct_index` | 11 | 2 | defect: frame-row opening (step 4e); re-judge on a4d | gdb: `eval_assignment` -> `deref_target` = 2 for `first := \p` with DATA `@int: p S[0]`: the row p holds the declaration record. The old text reached the later `typeof` statements (11, the TypeRef refusal). Layer: frame-row read, fixed by 4e. |
| `typeof` | 3 | 11 | norm outcome of the new text (typeof into an int place); the text is outside today's norm and is rewritten in the set revision (phase B), not now | The run now passes the pointer lines and stops at `int: t_cell typeof(@i)`: typeof gives a TypeRef (#get-type), an int place refuses it (11); the golden's `int: t_cell 2` is the old code. First print line `@int: p (@ i)` against the golden's `@int: p @i`: spelling (the record prints in expression form). |
