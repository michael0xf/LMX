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
